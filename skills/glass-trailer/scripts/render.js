// node render.js <project> stills <outdir> t1 t2 ...   |   node render.js <project> frames <outdir> from to
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),pp=require('puppeteer-core');
(async()=>{const[,,proj,mode,out,...r]=process.argv;fs.mkdirSync(out,{recursive:true});
const b=await pp.launch({executablePath:process.env.CHROME,headless:'new',args:['--allow-file-access-from-files','--force-color-profile=srgb']});const g=await b.newPage();let bad=0;
g.on('pageerror',e=>{bad++;console.log('ERROR',e.message)});g.on('console',m=>{if(!/Slow network/.test(m.text()))console.log('NOTE',m.text())});
await g.setViewport({width:1920,height:1080});await g.goto(pathToFileURL(path.join(path.resolve(proj),'_film','film.html')).href);if(bad)process.exit(1);const m=await g.evaluate(()=>init());
if(mode=='stills')fs.writeFileSync(path.join(proj,'info.json'),JSON.stringify(m));const shot=async(t,f)=>{await g.evaluate(t=>seek(t),t);await g.screenshot({path:f,type:'jpeg',quality:mode=='stills'?88:94})};
if(mode=='stills')for(const t of r)await shot(+t,path.join(out,`s_${(+t).toFixed(2).padStart(6,'0')}.jpg`));else for(let f=+r[0];f<+r[1];f++)await shot(f/60,path.join(out,String(f).padStart(5,'0')+'.jpg'));
process.exit(bad?1:0)})().catch(e=>{console.log('ERROR',e.message);process.exit(1)});
