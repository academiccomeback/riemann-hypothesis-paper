"""Check the 12 December release from a clone, using the standard library.

Use --pdf to check every heading, link and page boundary with PyMuPDF as well.
The checks concern file identity, navigation, review coverage and explicit
citations. They do not validate the mathematical inferences or run Lean.
"""
import csv
import hashlib
import json
import subprocess
import re
from bisect import bisect_left
import sys
from collections import Counter,defaultdict
from pathlib import Path

root=Path(__file__).resolve().parents[2]
records=root/'paper/tex/reviews/verification'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def rows(name):
    with (records/(name+'.csv')).open(encoding='utf8',newline='') as handle:
        return list(csv.DictReader(handle))

def read(name):
    return json.loads((records/(name+'.json')).read_text(encoding='utf8'))

def require(ok,detail):
    if not ok:
        raise SystemExit('Check failed for '+str(detail))

def check_passages(audit, index, repairs):
    """Read the published TeX and independently match recorded statement and proof spans."""
    starts=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|definition|construction|remark)\}')
    proofs=re.compile(r'\\begin\{proof\}(?:\[[^\]]*\])?(.*?)\\end\{proof\}',re.S)
    def digest(text):
        return hashlib.sha256(text.encode('utf8')).hexdigest() if text else ''

    mapping=rows('source_map')
    keyed={r['label']: r for r in mapping}
    by_label={r['label']: r for r in audit}
    headings={r['label']: r for r in index}
    require(len(mapping)==len(keyed)==len(audit) and set(keyed)==set(by_label),'source map')
    by_file=defaultdict(list)
    for r in mapping:
        k=r['label']
        require(r['file']==by_label[k]['file']+'.tex'==headings[k]['file'], k)
        require((r['number'],r['page'])==(headings[k]['number'],headings[k]['page']), k)
        by_file[r['file']].append(r)
    sections=root/'paper/tex/sections'
    require(len(by_file)==301 and set(by_file)=={f.name for f in sections.glob('*.tex')},'section files')
    total=0
    for file, entries in by_file.items():
        text=(sections/file).read_text(encoding='utf8')
        nl=[m.start() for m in re.finditer('\n',text)]
        def line(pos):
            return bisect_left(nl,pos)+1
        found=list(starts.finditer(text))
        require(len(found)==len(entries),file)
        blocks={}
        for block in proofs.finditer(text):
            span=str(line(block.start()))+'-'+str(line(block.end()-1))
            require(span not in blocks, (file,span))
            blocks[span]=block[1]+'\n'
        total+=len(blocks)
        for entry,m in zip(entries,found):
            k=entry['label']
            end=text.index(r'\end{'+m[1]+'}',m.end())
            body=text[m.start():end]
            require(m[1]==by_label[k]['env'] and ('@' in k or k in body), k)
            require((line(m.start()),line(end))==(int(entry['start']),int(entry['end'])), k)
            require(entry['revised_statement']==digest(body), (k,'statement'))
            ranges=entry['proof_ranges'].split(', ') if entry['proof_ranges'] else []
            require(len(ranges)==int(by_label[k]['assigned_proofs']), (k,'proof count'))
            selected=[]
            for span in ranges:
                require(span in blocks,(k,span))
                selected.append(blocks.pop(span))
            require(entry['revised_proof']==digest(''.join(selected)), (k,'proof text'))
        require(not blocks,(file,'unassigned proofs'))
    require(total==4518,'explicit proof block count')
    for repair in repairs:
        k=repair['label']
        entry=keyed[k]
        field=repair['span']
        require(entry['earlier_'+field]==repair['before_sha256'],(k,field,'earlier record'))
        expected=entry['revised_'+field]
        if k=='res:B.1' and field=='statement':
            # The concordance date was updated when the public edition was assembled.
            # Verify that this sentence accounts for the difference with the review copy.
            src=(sections/entry['file']).read_text(encoding='utf8')
            a=src.index(r'\begin{remark}',src.index(r'\section{Appendix B:'))
            passage=src[a:src.index(r'\end{remark}',a)]
            require(digest(passage)==expected,k)
            dated='We regenerated the concordance on 12~December~2026 from all 296 section files of Parts~0 to~XIV and Appendix~A. In particular,'
            original='It describes the paper as it stands on 11~December~2026: the 296 section files of Parts~0 to~14 and Appendix~A were read by script on that day, and'
            require(passage.count(dated)==1,k)
            expected=digest(passage.replace(dated,original))
        require(expected==repair['after_sha256'],(k,field,'review copy'))
    print('Matched',len(keyed),'entries and',total,'proof blocks to the TeX in',len(by_file),'files.')

def check_comparisons(index):
    """Check the publication cross-references. This does not assess priority."""
    known={r['label']:r for r in index}
    by_entry={}
    pairs=set()
    host='https://rh.academiccomeback.com'
    for r in rows('comparison_index'):
        n=int(r['entry'])
        k=r['label']
        link=r['article']
        require(link.startswith(host+'/new-mathematics#') and len(link.split('#')[-1])>0,link)
        require(by_entry.setdefault(n,link)==link,link)
        require(k in known and (n,k) not in pairs and int(r['occurrences'])>0,k)
        pairs.add((n,k))
        require(all(r[f]==known[k][f] for f in ('environment','number','page')),k)
        require(r['pdf']==host+'/paper.pdf#page='+r['page'],k)
    require(len(set(by_entry.values()))==len(by_entry),'unique comparison anchors')
    require(set(by_entry)==set(range(1,len(by_entry)+1)),'comparison numbering')
    els=rows('comparison_declarations')
    for r in els:
        require(by_entry.get(int(r['entry']))==r['article'],r['article'])
        require(r['declaration'] and r['file'].endswith('.lean') and int(r['line'])>=1,r['declaration'])
    require(by_entry and els,'comparison references')
    print(len(by_entry),'comparisons,',len(pairs),'links between topics and numbered passages and',len(els),'Lean locators.')

def check():
    data=read('edition')
    require(sha(root/'paper.pdf')==data['sha256'],'paper.pdf')
    sources=read('edition_sources')
    for path,digest in sources.items():
        require(sha(root/path)==digest,path)
    require(len(sources)==data['normalized_source_files'],'build inputs')
    print(len(sources),'build files and the distributed PDF match their SHA-256 digests.')
    audit=rows('audit')
    index=rows('edition_pages')
    labels={r['label'] for r in audit}
    require(len(labels)==len(audit)==len(index)==5502,'inventory size')
    require(labels=={r['label'] for r in index},'edition index')
    require(len(set(r['number'] for r in index))==len(index),'unique printed numbers')
    require(all(1<=int(r['page'])<=data['pages'] for r in index),'pages')
    require(sum(r['counted']=='yes' for r in audit)==5101,'numbered results')
    require(sum(int(r['assigned_proofs']) for r in audit)==4518,'proof blocks')
    require(Counter(r['status'] for r in audit)=={'issue':2485,'checked':3017},'review decisions')
    findings={(r['label'],f)for r in audit for f in ('statement','proof') if r[f]=='issue'}
    repairs=rows('repair_map')
    require(len(repairs)==len(findings)==2918 and {(r['label'],r['field'])for r in repairs}==findings,'review fields')
    changes=rows('corrections')
    ids={r['series']+'.'+r['seq'] for r in changes}
    require(len(ids)==len(changes)==data['corrections'],'edit sequence')
    require(len({r['file']for r in changes})==data['corrected_files'],'edit files')
    for r in repairs:
        if r['change']!='edited in place':
            require(r['note'] and r['evidence'],r['label'])
        if r['evidence']:
            require(set(r['evidence'].split(', '))<=ids,r['label'])
    check_passages(audit,index,repairs)
    check_comparisons(index)
    old=rows('former_ledger_review')
    require({int(r['number'])for r in old if r['reading']}==set(range(1,78)),'former Ledger entries')
    print(len(labels),'entries,',len(findings),'flagged fields and 77 former Ledger entries accounted for.')
    order={r['label']:int(r['position']) for r in rows('reading_order')}
    require(set(order)==labels and set(order.values())==set(range(1,len(order)+1)),'reading order')
    exceptions={(r['source'],r['target'])for r in rows('current_loops') if r['status']=='reviewed' and r['reason']}
    edges={(r['source'],r['target'])for r in rows('current_proof_edges')}
    require(exceptions<=edges and len(exceptions)==186 and len(edges)==15410,'proof references')
    for source,target in edges-exceptions:
        require(order[target]<order[source],(source,target))
    print(len(edges-exceptions),'citations agree with the reading order after',len(exceptions),'documented exceptions.')
    rebuilt=read('rebuild')
    require(rebuilt['sha256']==data['sha256'] and rebuilt['inputs']==len(sources),'rebuild record')
    require(rebuilt['pages']==data['pages'] and rebuilt['bookmarks']==data['bookmarks'],'rebuild totals')
    require(rebuilt['link_targets']==data['internal_links']+data['external_links'],'rebuild links')
    require(rebuilt['toc_aux_out_identical'] and not rebuilt['normalized_mismatches'],'rebuild comparison')
    if '--pdf' in sys.argv:
        import pymupdf
        from pdf_navigation import verify_navigation
        with pymupdf.open(root/'paper.pdf') as doc:
            nav=verify_navigation(doc)
            others=read('edition_auxiliary')
            require(len(others)==data['other_labels'],'additional destinations')
            notes=doc.resolve_names()
            equations=0
            for row in others:
                target=notes[row['destination']]
                require(row['latex_page']==row['page']==target['page']+1,row['label'])
                if row['destination'].startswith('equation.'):
                    equations+=1
                    require(doc[target['page']].search_for('('+row['number']+')'),row['label'])
            require(equations==672,'numbered equations')
            print('Checked',len(others),'additional labels, including',equations,'numbered equations.')
        require(nav['results']==len(index) and not nav['issues'],'heading alignment')
        expected={(r['destination'],r['number'],int(r['page']),r['environment'])for r in index}
        actual={(r['name'],r['number'],r['page'],r['kind'])for r in nav['rows']}
        require(actual==expected,'printed numbers and headings')
        print('All printed headings agree with the edition index.',flush=True)
        subprocess.run([sys.executable,str(root/'paper/tex/pass5_pdf_check.py'),str(root/'paper.pdf')],check=True)
    print('Edition checks passed.')

if __name__=='__main__':
    check()

