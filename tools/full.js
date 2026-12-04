// node full.js OUTDIR URL : full-page shots at desktop and phone width, reports overflow and broken images
const p=require('puppeteer-core');(async()=>{const b=await p.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new'});
try{for(const [w,n] of [[1440,'desk'],[390,'mob']]){const pg=await b.newPage();await pg.setViewport({width:w,height:900});await pg.emulateMediaFeatures([{name:'prefers-color-scheme',value:'light'}]);
await pg.goto(process.argv[3],{waitUntil:'load',timeout:60000});
await pg.evaluate(async()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');await Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>{i.onload=i.onerror=r})));});
console.log(n,'scrollWidth',await pg.evaluate(()=>document.documentElement.scrollWidth),'broken',await pg.evaluate(()=>[...document.images].filter(i=>!i.naturalWidth).length));
await pg.screenshot({path:`${process.argv[2]}/page-${n}.png`,fullPage:true});}}finally{await b.close();}})();
