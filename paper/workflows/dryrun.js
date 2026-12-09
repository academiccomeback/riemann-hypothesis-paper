// Dry run of a workflow script: node dryrun.js SCRIPT.js [--show N]
// Replaces agent() by a stub, prints for every agent call its label, the model, the prompt length and whether the
// prompt contains "undefined" or an unresolved ${...}; --show N prints the N-th prompt in full.
const fs = require('fs')
const src = fs.readFileSync(process.argv[2], 'utf8').replace('export const meta', 'const meta')
const show = process.argv.includes('--show') ? Number(process.argv[process.argv.indexOf('--show') + 1]) : -1
let n = 0
const stubResult = (schema) => {
  const o = {}
  for (const [k, v] of Object.entries((schema && schema.properties) || {})) {
    o[k] = v.type === 'number' ? 1 : v.type === 'boolean' ? true : v.type === 'array' ? [] : 'x'
  }
  return o
}
const agent = async (prompt, opts) => {
  n++
  const bad = /undefined|\$\{|\[object Object\]/.test(prompt)
  console.log(String(n).padStart(3), (opts.label || '').padEnd(34), (opts.model || 'fable').padEnd(6), opts.effort, String(prompt.length).padStart(6), bad ? 'SUSPECT' : 'ok')
  if (n === show) console.log('-----\n' + prompt + '\n-----')
  return stubResult(opts.schema)
}
const parallel = async (thunks) => Promise.all(thunks.map(t => t().catch(e => { console.log('THROW', e.message); return null })))
const phase = () => {}
const log = (m) => console.log('   log:', m)
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor
new AsyncFunction('agent', 'parallel', 'phase', 'log', 'args', src)(agent, parallel, phase, log, undefined)
  .then(r => console.log('RETURN', JSON.stringify(r).slice(0, 600)))
  .catch(e => console.log('SCRIPT ERROR', e))
