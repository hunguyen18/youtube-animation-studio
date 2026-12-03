"""Render deterministic SVG frames to MP4; optional narration audio."""
import argparse, subprocess, tempfile, pathlib, shutil, json, sys
import cairosvg
p=argparse.ArgumentParser();p.add_argument('project');p.add_argument('output');p.add_argument('--audio');p.add_argument('--fps',type=int,default=30);p.add_argument('--width',type=int,default=1920);a=p.parse_args()
if not shutil.which('ffmpeg') or not shutil.which('node'):sys.exit('Install Node.js and FFmpeg first')
if a.width<16 or a.width%32:sys.exit('Width must be a multiple of 32')
root=pathlib.Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
 d=pathlib.Path(tmp);subprocess.run(['node',str(root/'render.cjs'),str(pathlib.Path(a.project).resolve()),tmp,str(a.fps)],check=True)
 for f in sorted(d.glob('frame*.svg')):cairosvg.svg2png(url=str(f),write_to=str(f.with_suffix('.png')),output_width=a.width,output_height=a.width*9//16)
 cmd=['ffmpeg','-y','-loglevel','error','-framerate',str(a.fps),'-i',str(d/'frame%06d.png')]
 if a.audio:cmd+=['-i',a.audio,'-map','0:v:0','-map','1:a:0','-af','apad','-shortest','-c:a','aac']
 subprocess.run(cmd+['-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart',a.output],check=True)
