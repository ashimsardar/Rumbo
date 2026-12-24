import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const src=n=>fs.readFileSync(path.join(root,'dist',n),'utf8');
const nodes=new Map();
const node=id=>{if(!nodes.has(id))nodes.set(id,{id,innerHTML:'',textContent:'',value:'',open:false,addEventListener(){},focus(){},insertAdjacentHTML(_,v){this.innerHTML+=v},close(){},querySelector(){return null},remove(){}});return nodes.get(id)};
const values=new Map();
const context={console,URL,Blob,Request,Response,Date,JSON,Math,Number,TextEncoder,Promise,Array,Object,String,Set,Map,RegExp,Error,setTimeout:()=>1,clearTimeout(){},setInterval:()=>1,clearInterval(){},confirm:()=>true,alert(){},localStorage:{getItem:k=>values.get(k)||null,setItem:(k,v)=>values.set(k,v)},location:{hash:'#course',protocol:'http:'},navigator:{onLine:false},document:{hidden:false,getElementById:node,querySelector:()=>null,querySelectorAll:()=>[],addEventListener(){}},window:{addEventListener(){},scrollTo(){},speechSynthesis:{getVoices:()=>[],cancel(){},addEventListener(){}},matchMedia:()=>({matches:false})}};
vm.createContext(context);
for(let file of ['course.js','curriculum.js','curriculum-ui.js','app.js'])vm.runInContext(src(file),context,{filename:file});
function run(code){return vm.runInContext(code,context)}
assert.equal(run('course.length'),50);
assert.equal(run('curriculum.modules.length'),20);
assert.equal(run('curriculum.coverage.length'),50);
let checks=run(`curriculum.modules.reduce((n,m)=>n+m.checks.length+m.readChecks.length+m.audioChecks.length,0)`);assert.equal(checks,160);
run(`for(let m of curriculum.modules){
 if(m.minutes.reduce((a,b)=>a+b,0)!==60)throw Error(m.id+' timing');
 if(m.vocab.length!==8||m.checks.length!==3||m.readChecks.length!==3||m.audioChecks.length!==2)throw Error(m.id+' tasks');
 for(let q of [...m.checks,...m.readChecks,...m.audioChecks])if(q.choices.length!==3||q.key<0||q.key>=3||!q.why)throw Error(m.id+' answer key');
 for(let r of m.refs)if(!curriculum.sources[r])throw Error(m.id+' source');
 for(let k=0;k<7;k++){renderModule(m.id,k);if(!$('main').innerHTML.includes(m.title)||!$('main').innerHTML.includes(stages[k]))throw Error(m.id+' render '+k)}
}
for(let r of curriculum.coverage){if(!r.days.every(n=>n>=1&&n<=50)||!r.modules.every(id=>moduleById(id)))throw Error('coverage links')}`);
for(let id of run('curriculum.modules.map(m=>m.id)'))assert(fs.existsSync(path.join(root,'dist','lessons',id+'.md')));
// A perfect round, a wrong answer and a retry must produce real scores.
run(`let m=moduleById('M01');for(let [kind,qs] of [['g',m.checks],['r',m.readChecks],['a',m.audioChecks]])qs.forEach((q,i)=>moduleRemember(m.id,'p-'+kind+i,q.key));moduleCheck('M01');`);
assert.equal(run("moduleValue('M01','latest')"),'8');
run("moduleRemember('M01','p-g0',(moduleById('M01').checks[0].key+1)%3);moduleCheck('M01')");assert.equal(run("moduleValue('M01','latest')"),'7');assert.equal(run("moduleValue('M01','best')"),'8');
run("moduleRetry('M01')");assert.equal(run("moduleValue('M01','practiceChecked')"),'');assert.equal(run("moduleValue('M01','best')"),'8');
// Existing v3 backup, added drafts and module tutor turns survive unpacking.
run("s.done=[0,2];s.draft[0]='Hola';moduleRemember('M01','draft','Me llamo Ashim.');s.turns['module-M01']=['Hola'];s=unpack(JSON.parse(JSON.stringify(s)))");
assert.equal(run("s.done.join(',')"),'0,2');assert.equal(run("s.draft[0]"),'Hola');assert.equal(run("moduleValue('M01','draft')"),'Me llamo Ashim.');
run("location.hash='#module/M20/6';route()");assert(nodes.get('main').innerHTML.includes('Unfamiliar A2 tasks'));assert(nodes.get('main').innerHTML.includes('Write · 8 min'));
// User-entered draft and imported score values cannot become HTML.
run("moduleRemember('M20','draft','<img src=x onerror=alert(1)>');moduleRemember('M20','best','<img src=x>');renderModule('M20',6)");assert(!nodes.get('main').innerHTML.includes('<img'));assert(nodes.get('main').innerHTML.includes('&lt;img'));
run("moduleFinish('M01')");assert.equal(run('moduleCount()'),1);assert.equal(run("Number(moduleValue('M01','review'))-stamp()"),1);
run("moduleReview('M01')");assert.equal(run("Number(moduleValue('M01','review'))-stamp()"),3);
run("location.hash='#map';route()");assert(nodes.get('main').innerHTML.includes('Curriculum audit'));assert(nodes.get('main').innerHTML.includes('All 70 lesson files'));
run("location.hash='#lesson/15/6';route()");assert(nodes.get('body').innerHTML.includes('M04'));
run("location.hash='#lesson/1/1';route()");assert(nodes.get('body').innerHTML.includes('Six phrases'));
// The cache manifest references files that actually ship, with the same version in both scripts.
const list=JSON.parse(src('sw.js').match(/assetList=(\[.*\]);/)[1]);
for(let entry of list)assert(fs.existsSync(path.join(root,'dist',entry)),entry);
assert.equal(src('app.js').split('\n')[0],src('sw.js').split('\n')[0]);
console.log('PASS: 20 modules, 140 stage renders, 160 question keys, scores and retries, v3 backup compatibility, draft escaping, delayed review, route integration and cache manifest.');
