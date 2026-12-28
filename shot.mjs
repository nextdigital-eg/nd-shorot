import fs from 'node:fs';
let ws,id=0;const pending=new Map();
function send(m,p={}){const i=++id;ws.send(JSON.stringify({id:i,method:m,params:p}));return new Promise((res,rej)=>{pending.set(i,{res,rej});setTimeout(()=>{if(pending.has(i)){pending.delete(i);rej(new Error('t '+m))}},20000)})}
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const l=await(await fetch('http://127.0.0.1:9222/json/list')).json();const pg=l.find(t=>t.type==='page');
ws=new WebSocket(pg.webSocketDebuggerUrl);await new Promise((r,j)=>{ws.onopen=r;ws.onerror=j});
ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&pending.has(m.id)){const q=pending.get(m.id);pending.delete(m.id);m.error?q.rej(new Error('e')):q.res(m.result)}};
await send('Page.enable');await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride',{width:390,height:700,deviceScaleFactor:2,mobile:true});
await send('Page.navigate',{url:'file:///workspace/shorot/mock.html'});await sleep(1200);
const h=await send('Runtime.evaluate',{expression:'document.querySelector(".phone").offsetHeight',returnByValue:true});
const H=Math.min(Math.ceil(h.result.value),1400);
await send('Emulation.setDeviceMetricsOverride',{width:390,height:H,deviceScaleFactor:2,mobile:true});await sleep(500);
const r=await send('Page.captureScreenshot',{format:'png'});fs.writeFileSync('/workspace/shorot/shot.png',Buffer.from(r.data,'base64'));
console.log('shot h=',H);ws.close();
