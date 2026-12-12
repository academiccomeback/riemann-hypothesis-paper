"""Align PDF theorem destinations with the printed headings.

A page break can fall between amsthm's destination and its heading.
Move an anchor only when the corresponding printed heading is identified
on the same page or at the top of the next page.
The change preserves the name used by every incoming reference.
"""
import re,sys,json,unicodedata
from pathlib import Path
from collections import defaultdict,Counter

PARTS = "0 I II III IV V VI VII VIII IX X XI XII XIII XIV A".split()

def number(name):
    part,section,item=map(int,re.findall(r'\d+',name))
    if part==16:
        return f'{chr(64+section)}.{item}'
    return f'{PARTS[part]}.{section}.{item}'

def leaves(doc,n):
    kids=doc.xref_get_key(n,'Kids')
    if kids[0]=='array':
        for u in re.findall(r'(\d+) 0 R',kids[1]):
            yield from leaves(doc,int(u))
    else:
        yield doc.xref_get_key(n,'Names')[1]

def destination_refs(doc):
    root=int(doc.xref_get_key(doc.pdf_catalog(),'Names/Dests')[1].split()[0])
    return {k:int(v) for line in leaves(doc,root)
            for k,v in re.findall(r'\((theorem\.P\d+\.\d+\.\d+)\)\s*(\d+) 0 R',line)}

def anchors(doc):
    return {k:v for k,v in doc.resolve_names().items() if re.fullmatch(r'theorem\.P\d+\.\d+\.\d+',k)}

def headings(page):
    matches=[]
    spans=[span for block in page.get_text("dict")['blocks'] for line in block.get('lines',[]) for span in line['spans']]
    for i,first in enumerate(spans):
        if first['bbox'][0]>90 or first['color']!=0:continue
        # In numbered remarks the name is italic. Other environments open
        # in boldface. A cross-reference has a coloured number. Justified
        # type can split the number and name across separate line objects.
        if not re.search('Bold|Italic|CMBX|CMTI',first['font'],re.I):continue
        text=''
        for span in spans[i:i+3]:
            if span['color']!=0 or abs(span['bbox'][1]-first['bbox'][1])>2:break
            text+=' '+span['text']
        m=re.match(r'^(Proposition|Lemma|Definition|Corollary|Theorem|Remark|Construction)\s+([0A-DIVX]+\.(?:\d+\.)?\d+)(?!\d)',unicodedata.normalize('NFKC',text).strip())
        if m:matches.append((m[2],first['bbox'][1],m[1].lower()))
    return matches

def fix_navigation(doc):
    current=anchors(doc)
    if not current:return []
    refs=destination_refs(doc)
    updated=[]
    checked={}
    def marks(n):
        if n not in checked:checked[n]=headings(doc[n])
        return checked[n]
    for key,info in current.items():
        n=info['page']
        choices=[(n,y) for tag,y,_ in marks(n) if tag==number(key)]
        if not choices and n+1<len(doc):
            choices=[(n+1,y) for tag,y,_ in marks(n+1) if tag==number(key) and y<160]
        if len(choices)!=1:continue
        page,top=choices[0]
        xref=refs.get(key)
        if not xref:continue
        old=doc.xref_object(xref)
        if not re.fullmatch(r'\[\s*\d+ 0 R\s*/XYZ\s*[\d.]+\s*[\d.]+\s*null\s*\]',old):continue
        target=doc[page]
        y=target.rect.height-top+14
        if page==n and abs(y-info['to'][1])<4:continue
        doc.update_object(xref, f'[ {target.xref} 0 R /XYZ {info["to"][0]:.2f} {y:.2f} null ]')
        updated.append(dict(name=key,number=number(key),before=n+1,after=page+1))
    return updated

def verify_navigation(doc):
    targets=anchors(doc)
    bypage=defaultdict(list)
    for name,dest in targets.items():bypage[dest['page']].append(name)
    issues=[]
    rows=[]
    for n,keys in sorted(bypage.items()):
        pg=doc[n]
        marks=headings(pg)
        for key in keys:
            num=number(key)
            pos=pg.rect.height-targets[key]['to'][1]
            cand=sorted([(round(y-pos,2),typ,round(y,2)) for label,y,typ in marks if label==num],key=lambda t:abs(t[0]))
            line=dict(name=key,number=num,page=n+1,offset=round(pos,2),printed=cand[0][2] if cand else None,kind=cand[0][1] if cand else None)
            rows.append(line)
            if not cand or not 9<=cand[0][0]<=19:
                issues.append(line)
    return dict(results=len(rows),issues=issues,rows=rows)

def auxiliary_labels(doc,aux):
    # With explicit tags a non-starred equation can produce a duplicate
    # destination which points to an entirely different formula. Check all
    # non-theorem labels against the corresponding TeX page.
    names=doc.resolve_names()
    rows=[]
    for l in Path(aux).read_text(encoding='utf-8').splitlines():
        if not l.startswith(r'\newlabel') or '@cref' in l or l.startswith(r'\newlabel{tocindent'):continue
        m=re.match(r'^\\newlabel\{([^}]+)\}\{\{(.*?)\}\{(\d+)\}\{.*\}\{([^{}]+)\}\{\}\}',l)
        if not m:raise ValueError('Unrecognised label '+l[:52])
        k,num,pg,anchor=m.groups()
        if anchor not in names:raise ValueError('Missing destination for '+k)
        if anchor.startswith('theorem.'):continue
        actual=names[anchor]['page']+1
        rows.append(dict(label=k,number=num,latex_page=int(pg),destination=anchor,page=actual))
    return rows

if __name__=='__main__':
    import pymupdf
    d=pymupdf.open(sys.argv[1])
    if '--simulate' in sys.argv:
        edits=fix_navigation(d)
        print('Destination adjustments',len(edits),'including',sum(e['before']!=e['after'] for e in edits),'page corrections',flush=True)
        d=pymupdf.open(stream=d.tobytes(),filetype='pdf')
    report=verify_navigation(d)
    print('Checked',report['results'],'headings. Issues',len(report['issues']),report['issues'][:4])
    if '--aux' in sys.argv:
        aux=auxiliary_labels(d,sys.argv[sys.argv.index('--aux')+1])
        report['auxiliary']=aux
        bad=[r for r in aux if r['page']!=r['latex_page']]
        report['issues'].extend(bad)
        print('Checked',len(aux),'additional labels. Issues',len(bad),bad[:4])
    if len(sys.argv)>2 and not sys.argv[2].startswith('--'):
        Path(sys.argv[2]).write_text(json.dumps(report,ensure_ascii=False,indent=1),encoding='utf-8')
    if report['issues'] or not report['results']:raise SystemExit(1)

