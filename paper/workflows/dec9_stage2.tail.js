
// ---------------------------------------------------------------------------------------------------------------
// STAGE 2 of the Claude pass of 9 Dec 2026: per file, follow-up closing runs (a loop that stops when the file is
// closed, when a run writes nothing, or at the cap set for the file), then, after ALL closing loops have ended, the
// independent referee of everything that has not been refereed today.
// ---------------------------------------------------------------------------------------------------------------
const FILES = __FILES__
const CHUNK = 24
const isLedgerLabel = (l) => /ledger|led$/i.test(String(l).split(':').pop())

phase('Close')
log(`Stage 2: ${FILES.length} files; follow-up closing runs allowed: ${FILES.reduce((a, f) => a + f.maxRuns, 0)} at most, on ${FILES.filter(f => f.maxRuns > 0).length} files`)

const closeLoop = async (f) => {
  const p4 = [...(f.p4 || [])]
  let run = f.startRun, n = 0, last = null
  while (n < f.maxRuns) {
    const model = (n === 0 && f.model === 'fable') ? 'fable' : 'opus'
    const j = { key: f.key, part: f.part, model, ledger: last ? last.ledger_remarks_after : f.ledger, labels: last ? [] : (f.labels || []), note: f.note || '' }
    const opts = model === 'fable' ? { effort: 'xhigh' } : { model: 'opus', effort: 'xhigh' }
    const r = await agent(prompt(j, run, f.restored), { ...opts, label: `close4:${f.key}:run${run}`, phase: 'Close', schema: SCHEMA })
    n++; run++
    if (!r) break
    last = r
    for (const l of (r.changed_or_added || [])) if (!p4.includes(l)) p4.push(l)
    const own = (r.ledger_remarks_after || 0) - (r.inherited || []).length
    log(`${f.key} run ${run - 1}: Ledger ${r.ledger_remarks_before} -> ${r.ledger_remarks_after} (${(r.inherited || []).length} inherited); entry points ${r.entry_points_written} written, ${r.entry_points_open} open; ${r.compiled ? 'compiled' : 'NOT COMPILED'}`)
    if ((r.entry_points_open || 0) === 0 || own <= 0) break
    if ((r.entry_points_written || 0) === 0) break
  }
  return { key: f.key, p4, runs: n, after: last ? last.ledger_remarks_after : f.ledger, open: last ? last.entry_points_open : null, written: last ? last.entry_points_written : 0, compiled: last ? last.compiled : true }
}
const closed = await parallel(FILES.map(f => () => f.maxRuns > 0 ? closeLoop(f) : Promise.resolve({ key: f.key, p4: f.p4 || [], runs: 0, after: f.ledger, open: null, written: 0, compiled: true })))

phase('Referee')
const refFile = async (f, c) => {
  const p4 = ((c && c.p4) || f.p4 || []).filter(l => !isLedgerLabel(l))
  const s4 = new Set(p4)
  const items = [
    ...(f.added || []).filter(l => !s4.has(l) && !isLedgerLabel(l)).map(l => ['added', l]),
    ...(f.stmt || []).filter(l => !s4.has(l) && !isLedgerLabel(l)).map(l => ['stmt', l]),
    ...(f.proof || []).filter(l => !s4.has(l) && !isLedgerLabel(l)).map(l => ['proof', l]),
    ...p4.map(l => ['p4', l]),
  ]
  if (!items.length && !f.sweep) return []
  const m = Math.max(1, Math.ceil(items.length / CHUNK))
  const size = Math.max(1, Math.ceil(items.length / m))
  const out = []
  for (let i = 0; i < m; i++) {
    const part = items.slice(i * size, (i + 1) * size)
    const pick = (k) => part.filter(x => x[0] === k).map(x => x[1])
    const rep = f.refereed1 ? 'referee4c' : 'referee4'
    const r = { key: f.key, part: f.part, snapshot: f.snapshot, pass4: true, refereed1: !!f.refereed1, rep, idx: i + 1, of: m, wave: 2, added: pick('added'), stmt: pick('stmt'), proof: pick('proof'), p4: pick('p4'), n: part.length }
    const lab = `${rep}:${f.key}${m > 1 ? ':' + (i + 1) + '/' + m : ''}`
    const x = await agent(refPrompt(r), { model: 'opus', effort: 'xhigh', label: lab, phase: 'Referee', schema: REF_SCHEMA })
    if (x) {
      log(`${lab}: ${x.results_audited} audited: ${x.exact} exact, ${x.deviations} dev, ${x.wrong} wrong, ${x.not_checked} n/c; proofs ${x.proofs_reviewed}: ${x.proofs_sound} sound, ${x.blockers} blockers, ${x.majors} majors, ${x.outlines_found} outlines, ${x.proofs_repaired} repaired; Ledger now ${x.ledger_remarks_after}; ${x.compiled ? 'compiled' : 'NOT COMPILED'}`)
      out.push({ key: f.key, idx: i + 1, of: m, ...x })
    } else out.push(null)
  }
  return out
}
const refRes = await parallel(FILES.map((f, i) => () => refFile(f, closed[i])))
const okC = closed.filter(Boolean)
const okR = (refRes || []).filter(Boolean).flat().filter(Boolean)
const sum = (xs, f) => xs.reduce((a, r) => a + (r[f] || 0), 0)
const lastOf = {}
for (const r of okR) lastOf[r.key] = r
return {
  files: FILES.length,
  closing_runs: sum(okC, 'runs'),
  close_rows: okC.filter(c => c.runs > 0).map(c => `${c.key} runs${c.runs} ledger${c.after} open${c.open}`),
  referee_runs: okR.length, referee_failed: (refRes || []).flat().filter(x => x === null).length,
  audited: sum(okR, 'results_audited'), exact: sum(okR, 'exact'), deviations: sum(okR, 'deviations'), wrong: sum(okR, 'wrong'), not_checked: sum(okR, 'not_checked'),
  proofs_reviewed: sum(okR, 'proofs_reviewed'), proofs_sound: sum(okR, 'proofs_sound'), blockers: sum(okR, 'blockers'), majors: sum(okR, 'majors'), outlines: sum(okR, 'outlines_found'), proofs_repaired: sum(okR, 'proofs_repaired'), ledger_restored: sum(okR, 'ledger_restored'), inherited_resolved: sum(okR, 'inherited_resolved'),
  ledger_after: Object.values(lastOf).reduce((a, r) => a + (r.ledger_remarks_after || 0), 0),
  needs_proof_repair: okR.reduce((a, r) => a + (r.needs_proof_repair || []).length, 0),
  not_compiled: okR.filter(r => !r.compiled).map(r => r.key + ':' + r.idx),
}
