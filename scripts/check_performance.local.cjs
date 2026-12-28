const {chromium}=require('/tmp/omnirush/muftai-node/node_modules/playwright');
const fs=require('node:fs'),path=require('node:path');
const roots={before:'/mnt/c/Users/Lenovo/OneDrive/Desktop/muftai-seo-fixed',after:path.resolve(__dirname,'..')};
const mime={'.html':'text/html','.css':'text/css','.js':'application/javascript','.json':'application/json','.png':'image/png','.svg':'image/svg+xml','.webp':'image/webp'};
(async()=>{
 const browser=await chromium.launch({headless:true}); const results=[];
 for(const [version,root] of Object.entries(roots)) for(const routePath of ['/','/pages/blog/kling-ai-guide','/pages/blog/ollama-local-ai-models-free-hindi']){
  const ctx=await browser.newContext({viewport:{width:390,height:844},deviceScaleFactor:1});
  await ctx.route('**/*',async route=>{
   const url=new URL(route.request().url());
   if(url.hostname!=='127.0.0.1')return route.abort();
   let file=path.join(root,decodeURIComponent(url.pathname));
   if(fs.existsSync(file)&&fs.statSync(file).isDirectory())file=path.join(file,'index.html');
   if(!fs.existsSync(file)&&!path.extname(file))file+='.html';
   if(!file.startsWith(root)||!fs.existsSync(file))return route.fulfill({status:404,body:'Not found'});
   return route.fulfill({status:200,contentType:mime[path.extname(file)]||'application/octet-stream',body:fs.readFileSync(file)});
  });
  const page=await ctx.newPage(); const cdp=await ctx.newCDPSession(page);
  await cdp.send('Emulation.setCPUThrottlingRate',{rate:4});
  await page.addInitScript(()=>{window.audit={shifts:[],lcp:[]};
   new PerformanceObserver(l=>l.getEntries().forEach(e=>{if(!e.hadRecentInput)window.audit.shifts.push({value:e.value,sources:(e.sources||[]).map(s=>({tag:s.node?.tagName,id:s.node?.id,className:s.node?.className,previous:s.previousRect,current:s.currentRect}))});})).observe({type:'layout-shift',buffered:true});
   new PerformanceObserver(l=>l.getEntries().forEach(e=>window.audit.lcp.push({startTime:e.startTime,url:e.url,tag:e.element?.tagName,id:e.element?.id,className:e.element?.className}))).observe({type:'largest-contentful-paint',buffered:true});
  });
  await page.goto('http://127.0.0.1:9876'+routePath); await page.waitForTimeout(5000);
  results.push({version,page:routePath,...await page.evaluate(()=>window.audit)}); await ctx.close();
 }
 fs.writeFileSync(path.join(__dirname,'LOCAL-PERFORMANCE.local.json'),JSON.stringify({method:'Local route-served Chromium sample; 390x844; 4x CPU throttle; external resources blocked; 5-second observation. Not a Lighthouse, field-CWV or production trace.',results},null,2));
 console.log(JSON.stringify(results.map(r=>({version:r.version,page:r.page,observedShiftSum:r.shifts.reduce((a,b)=>a+b.value,0),lastLcp:r.lcp.at(-1)})),null,2));
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
