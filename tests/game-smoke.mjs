import {readFileSync} from 'node:fs';
import {runInContext,createContext} from 'node:vm';
import assert from 'node:assert/strict';
const html=readFileSync(new URL('../index.html',import.meta.url),'utf8');
const script=html.split('<script>')[1].split('</script>')[0];
function boot(existing) {
 const el=new Map(), callbacks={}, memory=new Map(existing);
 const canvas=new Proxy({},{get:(_,k)=>['createRadialGradient','createLinearGradient'].includes(k)?()=>({addColorStop(){}}):()=>{}});
 function element(){return {dataset:{},setAttribute(){},style:{setProperty(){}},children:[],append(x){this.children.push(x)},replaceChildren(...x){this.children=x},getContext(){return canvas},querySelector(){return null},focus(){}}}
 for(const [,id] of html.matchAll(/id="([^"]+)"/g)) el.set(id,element());
 const math=Object.create(Math);math.random=()=>.5;
 const c=createContext({Math:math,console,document:{getElementById:i=>el.get(i),createElement:element,querySelectorAll:()=>[]},window:{addEventListener(k,v){callbacks[k]=v}},localStorage:{getItem:k=>memory.get(k),setItem:(k,v)=>memory.set(k,v)},performance:{now:()=>0},requestAnimationFrame(){},setTimeout(){return 1},clearTimeout(){}});
 runInContext(script,c);
 return {eval:js=>runInContext(js,c),el,memory,callbacks};
}
const a=boot(),go=a.eval;
function drill(){go('move(0,1)');if(go('paused')){const b=a.el.get('dialog').children.findLast(e=>e.textContent==='Continue');assert.ok(b,'a fossil must pause with Continue');b.onclick()}}
assert.equal(go('switchExpedition(1)'),false);
go('scan()');
assert.equal(go('fuel'),98);
assert.equal(go('surveySignals.length'),2);
assert.ok(go('surveyRoute(8,2).total < surveyRoute(13,4).total'));
go('bankCargo()');
assert.equal(go('fuel'),100);
assert.equal(go('state.runs'),0);
for(let i=0;i<3;i++)drill();
go('bankCargo()');
assert.equal(go('state.bank'),0);
assert.equal(go('state.safeRuns'),0);
for(let i=0;i<23;i++)drill();
assert.equal(go('y'),23);
go('move(0,1)');assert.equal(go('y'),23);
go('bankCargo()');assert.equal(go('state.layers.length'),3);assert.equal(go('state.safeRuns'),1);
const choose=i=>a.el.get('dialog').children.at(i).onclick();
// Mock innerHTML replacement so modal options mirror the browser.
Object.defineProperty(a.el.get('dialog'),'innerHTML',{set(){this.children=[]}});
go('lab()');choose(2);choose(0);choose(1);choose(0);choose(1);choose(0);choose(0);choose(0);choose(1);choose(0);
assert.equal(go('state.master'),true);
assert.equal(go('inWorkshop'),true);go('closeWorkshop()');
assert.equal(go('switchExpedition(2)'),false);
assert.equal(go('switchExpedition(1)'),true);
go('move(0,1)');assert.equal(go('switchExpedition(0)'),false);
for(let i=0;i<3;i++)drill();
go('fuel=0;bankCargo()');assert.equal(go('expeditionEvidence()'),false);
go("$('newsite').onclick()");for(let i=0;i<4;i++)drill();
go('bankCargo()');assert.equal(go('expeditionEvidence()'),true);
const b=boot(a.memory);
assert.equal(b.eval('expeditionEvidence()'),true);
go('expeditionLab()');choose(0);assert.equal(go('state.completed.includes(1)'),false);choose(0);choose(1);choose(2);choose(2);choose(0);
assert.equal(go('state.completed.includes(1)'),true);
const credits=go('state.bank');
go('expeditionLab()');assert.equal(go('state.bank'),credits);
assert.equal(go('switchExpedition(2)'),true);
const c=boot(a.memory);
assert.equal(c.eval('state.expedition'),2);
assert.equal(c.eval('canLaunch(2)'),true);
go("$('newsite').onclick()");for(let i=0;i<4;i++)drill();
go("bankCargo(); activateTimelineRuler=()=>{}; expeditionLab()");choose(2);choose(0);choose(0);
assert.equal(go('state.completed.includes(2)'),true);
const ev={key:' ',target:{closest:()=>({closest:()=>false})},preventDefault(){throw Error('focused controls should keep space')}};
c.callbacks.keydown(ev);
console.log('PASS: gates, drilling, no empty-return farming, mastery, rescue, evidence persistence, retry, rewards, keyboard controls.');

