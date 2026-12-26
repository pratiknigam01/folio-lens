// Run with node test.cjs. No dependencies or network required.
const assert = require('node:assert/strict')
const vm = require('node:vm')
const html = require('node:fs').readFileSync('index.html','utf8')
const elements = {period:{value:'66'}}
const context = vm.createContext({
 document:{getElementById:id=>elements[id]??={style:{}}},
 setInterval:()=>{}
})
const run = code=>vm.runInContext(code,context)
run(html.split('<script>')[1].split('</script>')[0])
assert.match(elements.rows.innerHTML,/INFY.NS/)
assert.equal(run('anomaly(Array(100).fill(10))'),0)
assert.equal(run('anomaly([...Array(100).fill(10),30])'),100)
assert.equal(run('anomaly([1,2])'),null)
assert.throws(()=>run("parse('ITC.NS,-1,10')"))
assert.throws(()=>run("parse('ITC.NS,1,10\\nitc.ns,4,4')"))
run("render([{s:'ITC.NS',q:3,c:10,p:{'2026-12-22':5,'2026-12-23':15}}],true)")
assert.match(elements.stats.innerHTML,/45.00/)
assert.match(elements.stats.innerHTML,/50.00%/)
assert.match(elements.stats.innerHTML,/200.00%/)
console.log('Portfolio checks passed')
