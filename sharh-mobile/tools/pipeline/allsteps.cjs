const { chromium } = require('playwright');const fs=require('fs');
const unit=process.argv[2];const shots=process.argv[3];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('http://localhost:4173/');await p.waitForTimeout(1500);const d=JSON.parse(fs.readFileSync(`public/content/b1/${unit}.json`));
if(shots)fs.mkdirSync(shots,{recursive:true});
for(const l of d.lessons){for(let s=0;s<l.steps.length;s++){await p.goto(`http://localhost:4173/#/lesson/${unit}/${l.n}?s=${s}`);await p.waitForTimeout(250);
 const t=await p.evaluate(()=>document.querySelector('.step-body')?.innerText.length||-1);let t2=t;if(t<0){await p.waitForTimeout(1500);t2=await p.evaluate(()=>document.querySelector('.step-body')?.innerText.length||-1)}if(t2<0)errs.push(`empty ${l.n}/${s}`);
 if(shots)await p.screenshot({path:`${shots}/${l.n}-${s}.png`,fullPage:true});}}
console.log('errors',errs.slice(0,20));await b.close();})();
