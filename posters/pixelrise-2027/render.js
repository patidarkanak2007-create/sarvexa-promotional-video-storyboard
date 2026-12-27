const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/poster.html');await p.waitForLoadState('networkidle');
await p.screenshot({path:__dirname+'/pixelrise-2027-with-logo.png'});
await p.addStyleTag({content:'.logo{display:none}'});await p.screenshot({path:__dirname+'/pixelrise-2027-no-logo.png'});await b.close()})()
