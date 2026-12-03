// Stream SVG frames as JSON lines to stdout (for export_skia.py). Usage: node stream.cjs project.json fps [start] [count]
const fs=require('fs'),e=require('./bundle.cjs');
const [input,fpsArg='30',startArg='0',countArg='']=process.argv.slice(2);
const fps=Number(fpsArg),p=e.validate(JSON.parse(fs.readFileSync(input,'utf8')));
const total=Math.ceil(p.scenes.reduce((a,s)=>a+s.duration,0)*fps);
const start=Number(startArg),end=countArg?Math.min(total,start+Number(countArg)):total;
let i=start;
function pump(){while(i<end){const ok=process.stdout.write(JSON.stringify(e.frame(p,i/fps))+'\n');i++;if(!ok){process.stdout.once('drain',pump);return;}}}
if(process.env.COUNT_ONLY){console.log(total);}else pump();
