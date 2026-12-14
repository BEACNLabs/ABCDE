/* Exercise the self-contained ledger without browser access or third-party modules. */
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path')
const html=fs.readFileSync(path.resolve(__dirname,'../ledger.html'),'utf8')
const data=html.split('<script id="payload" type="application/json">')[1].split('</script>')[0]
const script=html.split('<script>')[1].split('</script>')[0]
const elements={}
for (const [,id] of html.matchAll(/ id="(.*?)"/g)) elements[id]={textContent:'',value:'',innerHTML:'',parentElement:{},addEventListener(){},scrollIntoView(){}}
elements.payload.textContent=data
const context=vm.createContext({document:{getElementById:id=>elements[id]},URLSearchParams,location:{search:''},check:require('node:assert/strict')})
vm.runInContext(script,context)
const test=s=>vm.runInContext(s,context)
test("check.equal(selected.length,115);check.equal(exactSum(selected),'2,194,789,685.009696')")
test("check.equal(money('-0.785633'),'−0.785633');check.equal(db.statements.length,62)")
test("for(const [title,...args] of cases){preset(...args);check.ok(selected.length>0,title);check.ok(makeCSV(selected).includes(selected[0].h),title)}")
test("preset('POOLS','2021-03-16');check.equal(selected.length,5);check.equal(exactSum(selected),'190,000,000');check.ok($('rows').innerHTML.includes('b1e4b5096'))")
test("preset('POOLS','2021-03-16','2021-03-19');check.equal(exactSum(selected),'486,564,896')")
test("preset('HUB','2021-09-02','2021-09-03');check.equal(selected.length,15);check.equal(exactSum(selected),'15,578,260.848623');check.ok($('rows').innerHTML.includes('Polymarket'))")
test("preset('IO_EXACT','2025-10-04');check.ok($('rows').innerHTML.includes('766f75bf'));check.ok($('rows').innerHTML.includes('14,178.562962'))")
test("preset('POOLS','','','','live');check.equal(selected.length,1);check.equal(exactSum(selected),'20,000,000')")
test("preset('WALLET_A');check.equal(selected.length,357);check.equal(exactSum(selected),'745,424,378.643078')")
test("preset('WALLET_A_NEXT');check.equal(selected.length,322);check.equal(exactSum(selected),'252,357,570.473679')")
test("preset('WALLET_A_NEXT','','','100M branch');check.equal(selected.length,15);check.equal(exactSum(selected),'11,839,979.327045')")
test("preset('SERVICE_RETURN');check.equal(selected.length,31);check.equal(exactSum(selected),'329,501,729.726777');$('next').onclick();check.equal(page,1);$('prev').onclick();check.equal(page,0)")
test("preset('');check.equal(selected.length,5376);check.equal(new Set(selected.map(r=>r.h)).size,4401);check.equal(makeCSV(selected).split('\\n').length,5378);for(const r of selected)check.ok(makeRow(r).includes(r.h))")
test("preset('','','','badwordnonmatch123');check.ok(!selected.length);$('clear').onclick();check.equal(selected.length,115)")
test("preset('POOLS','2021-01-01','2021-12-31','','after');check.equal(new Set(selected.map(r=>r.t.slice(0,10))).size,4)")
console.log('Ledger checks passed for every row, all shortcuts, date and broadcast filters, receipts, totals, pagination and CSV export.')
const tableMarkup=fs.readFileSync(path.resolve(__dirname,'../brief.html'),'utf8')
const chartCode=tableMarkup.split('<script>')[1].split('</script>')[0]
const parts={};const triggers=[0,1].map(n=>({dataset:{mode:String(n)},setAttribute(k,v){this[k]=v},addEventListener(k,fn){this[k]=fn}}))
const mini={getElementById(id){return parts[id]??={style:{}}},querySelectorAll(){return triggers}}
vm.runInNewContext(chartCode,{document:mini})
const verify=require('node:assert/strict')
for(const n of [0,1,0]){
  triggers[n].click()
  verify.equal(triggers[n]['aria-pressed'],'true')
  verify.equal(parts.market.textContent,n?'475,927.22 ADA':'803,746.72 ADA')
  verify.equal(parts.rows.innerHTML.split('<tr>').length,10)
  verify.ok(parts.rows.innerHTML.includes(n?'06:05:15':'05:53:32'))
}
console.log('Both dollar-chart views and transaction times checked.')
