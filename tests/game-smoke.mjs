import {readFileSync} from 'node:fs';
import {runInContext,createContext} from 'node:vm';
import assert from 'node:assert/strict';
const html=readFileSync(new URL('../index.html',import.meta.url),'utf8');
const script=html.split('<script>')[1].split('</script>')[0];
function boot(existing) {
 const el=new Map(), callbacks={}, memory=new Map(existing);
 const canvas=new Proxy({},{get:(_,k)=>['createRadialGradient','createLinearGradient'].includes(k)?()=>({addColorStop(){}}):()=>{}});
 function element(){return {dataset:{},classList:{add(){},remove(){},toggle(){}},setAttribute(){},style:{setProperty(){}},children:[],contains(x){return this.children.includes(x)},append(x){this.children.push(x)},replaceChildren(...x){this.children=x},getContext(){return canvas},toDataURL(){return "data:image/png;base64,"},querySelector(){return null},scrollIntoView(){},focus(){}}}
 for(const [,,id] of html.split('<script>')[0].matchAll(/\sid=(["'])(.*?)\1/g)) el.set(id,element());
 // The production heading is nested inside the progress panel.
 el.get("nextExpeditionTitle").parentElement=element();
 const math=Object.create(Math);math.random=()=>.5;
 const c=createContext({Math:math,console,matchMedia:()=>({matches:false}),document:{getElementById:i=>el.get(i),createElement:element,querySelectorAll:()=>[]},window:{scrollTo(){},addEventListener(k,v){callbacks[k]=v}},localStorage:{getItem:k=>memory.get(k),setItem:(k,v)=>memory.set(k,v)},performance:{now:()=>0},requestAnimationFrame(){},setTimeout(){return 1},clearTimeout(){}});
 runInContext(script,c);
 el.get("enterMine").onclick();
 return {eval:js=>runInContext(js,c),el,memory,callbacks};
}
const a=boot(),go=a.eval;
function drill(){go('move(0,1)');if(go('paused')){const b=a.el.get('dialog').children.findLast(e=>e.textContent==='Continue');assert.ok(b,'a fossil must pause with Continue');b.onclick({detail:0,preventDefault(){}})}}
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
const choices=()=>a.el.get('dialog').children;
const choose=i=>choices().at(i).onclick();
function select(label){const button=choices().find(x=>x.textContent===label);assert.ok(button,label);button.onclick({detail:0,preventDefault(){}})}
// Mock innerHTML replacement so modal options mirror the browser.
Object.defineProperty(a.el.get('dialog'),'innerHTML',{set(){this.children=[]}});
const beforePermit=go('state.bank');
go('lab()');choose(2);choose(0);choose(1);choose(0);choose(1);choose(0);choose(0);choose(0);choose(1);select('Open Workshop');
assert.equal(go('state.master'),true);
assert.equal(go('state.bank'),beforePermit+350);
assert.equal(go('inWorkshop'),true);go('closeWorkshop()');
assert.equal(go('switchExpedition(2)'),false);
assert.equal(go('switchExpedition(1)'),true);
go('move(0,1)');assert.equal(go('switchExpedition(0)'),false);
for(let i=0;i<3;i++)drill();
go('fuel=0;bankCargo()');assert.equal(go('expeditionEvidence()'),false);
select('Continue at base');
go("$('newsite').onclick(); $('westTrail').onclick()");for(let i=0;i<7;i++)drill();
go('bankCargo()');assert.equal(go('expeditionEvidence()'),true);
const b=boot(a.memory);
assert.equal(b.eval('expeditionEvidence()'),true);
const beforeCanyon=go('state.bank');
go('expeditionLab()');choose(0);assert.equal(go('state.completed.includes(1)'),false);select('Retry field check');choose(1);choose(2);choose(2);select('Stay at base');
assert.equal(go('state.completed.includes(1)'),true);
const credits=go('state.bank');
assert.equal(credits,beforeCanyon+180);
go('expeditionLab()');assert.equal(go('state.bank'),credits);
assert.equal(go('switchExpedition(2)'),true);
const c=boot(a.memory);
assert.equal(c.eval('state.expedition'),2);
assert.equal(c.eval('canLaunch(2)'),true);
go("$('newsite').onclick()");for(let i=0;i<4;i++)drill();
go("bankCargo(); activateTimelineRuler=()=>{}; expeditionLab()");choose(2);choose(0);choose(0);
assert.equal(go('state.completed.includes(2)'),true);
assert.equal(c.eval('welcomeOpen'),false);
const ev={key:' ',target:{closest:()=>({closest:()=>false})},preventDefault(){throw Error('focused controls should keep space')}};
c.callbacks.keydown(ev);
// A shortcut must not steal activation from a focused link or disclosure.
for(const key of [' ','ArrowDown','r']) {
 const nativeControl={closest:()=>null};
 const event={key,target:{closest:s=>s.includes('a[href]')?nativeControl:null},
  preventDefault(){assert.fail('focused links keep their native keys')}};
 c.callbacks.keydown(event);
}
const keyboard=boot(), play=keyboard.eval;
const press=(key,repeat=false)=>keyboard.callbacks.keydown({key,repeat,preventDefault(){}});
press('ArrowDown');keyboard.callbacks.keyup({key:'ArrowDown'});
assert.equal(play('y'),1,'normal arrow input still drills');
assert.ok(play('fuel')<play('maxFuel()'));
press('R');assert.equal(play('y'),0,'uppercase Return shortcut works on its initial press');
const returnReport=keyboard.el.get('log').textContent;
assert.match(returnReport,/Returned safely/);
press('R',true);assert.equal(keyboard.el.get('log').textContent,returnReport,'held uppercase Return preserves the return report');
press('r',true);assert.equal(keyboard.el.get('log').textContent,returnReport,'held lowercase Return preserves the return report');
press('r');assert.equal(keyboard.el.get('log').textContent,'Already at base.','a separate press can still run the dock action');
console.log('PASS: gates, drilling, no empty-return farming, mastery, rescue, evidence persistence, retry, rewards, keyboard controls.');

