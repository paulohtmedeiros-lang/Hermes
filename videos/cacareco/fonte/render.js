const {chromium}=require('/opt/node-tools/node_modules/playwright');const fs=require('fs');const w=__dirname;
const dur=[...Array(11).keys()].map(i=>(fs.statSync(`${w}/v${i}.wav`).size-44)/2/22050);
fs.writeFileSync(w+'/out.html',fs.readFileSync(w+'/index.html','utf8').replace('DUR_JSON',JSON.stringify(dur)));
(async()=>{const b=await chromium.launch();const mk=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+w+'/out.html');await p.evaluate(()=>Promise.all([document.fonts.load('11px R'),document.fonts.load('11px B')]));return p};
const p0=await mk();const m=await p0.evaluate(()=>META());fs.writeFileSync(w+'/meta.json',JSON.stringify(m));console.log('TOT',m.TOT,m.S.map(x=>x.toFixed(2)).join(' '));
if(process.argv[2]){for(const t of process.argv.slice(2).map(Number)){await p0.evaluate(t=>render(t),t);await p0.screenshot({path:`${w}/t${String(t).padStart(5,'0')}.png`})}}
else{fs.rmSync(w+'/f',{recursive:true,force:true});fs.mkdirSync(w+'/f');const N=Math.round(m.TOT*30);let n=0;await Promise.all([0,1,2,3].map(async()=>{const p=await mk();while(n<N){const i=n++;await p.evaluate(t=>render(t),i/30);await p.screenshot({path:`${w}/f/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:93})}}));console.log('frames',N)}
await b.close()})()
