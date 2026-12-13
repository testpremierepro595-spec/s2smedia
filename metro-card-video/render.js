// usage: node render.js <outDir> [--frames a,b,c] [--workers N] [--jpeg]
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const args=process.argv.slice(2);const out=args[0];fs.mkdirSync(out,{recursive:true});
const opt=(k,d)=>{const i=args.indexOf(k);return i>=0?args[i+1]:d};
const workers=+opt('--workers',4);const jpeg=args.includes('--jpeg');
const ext=jpeg?'jpg':'png';
(async()=>{
  const browser=await chromium.launch({args:['--no-sandbox','--disable-gpu']});
  let frames=opt('--frames',null);
  const total=30*45;
  frames=frames?frames.split(',').map(Number):Array.from({length:total},(_,i)=>i);
  let next=0;const t0=Date.now();
  async function worker(){
    const ctx=await browser.newContext({viewport:{width:1080,height:1920},deviceScaleFactor:1});
    const page=await ctx.newPage();
    page.on('pageerror',e=>console.error('PAGEERR',e.message));
    await page.goto('file://'+path.resolve(__dirname,'scene.html'));await page.evaluate(()=>window.ready);
    while(true){
      const i=next++;if(i>=frames.length)break;const f=frames[i];
      await page.evaluate(f=>window.draw(f),f);
      await page.screenshot({path:path.join(out,`f_${String(f).padStart(5,'0')}.${ext}`),type:jpeg?'jpeg':'png',...(jpeg?{quality:96}:{})});
      if(i%50===0)console.log(i,'/',frames.length,((Date.now()-t0)/1000).toFixed(0)+'s');
    }
    await ctx.close();
  }
  await Promise.all(Array.from({length:workers},worker));
  await browser.close();console.log('done',((Date.now()-t0)/1000).toFixed(0)+'s');
})();
