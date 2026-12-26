const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(process.env.HTTPS_PROXY?{proxy:{server:process.env.HTTPS_PROXY}}:{}),c=await b.newContext({viewport:{width:430,height:900},deviceScaleFactor:4,isMobile:true}),p=await c.newPage();
await p.goto('https://decodespark.in/courses/generative-ai-course',{waitUntil:'load'});await p.waitForTimeout(2500);
await p.evaluate(()=>{for(const e of document.querySelectorAll('body *')){const s=getComputedStyle(e).position;if(s=='fixed'||s=='sticky')e.style.display='none'}});
const m=await p.$('main');console.log(await m.evaluate(e=>e.innerText));await m.screenshot({path:'rf/site_main.png'});await b.close()})()
