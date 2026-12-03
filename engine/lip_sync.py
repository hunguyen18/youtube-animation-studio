"""Convert Rhubarb JSON mouth cues into engine visemes. Rhubarb is optional and external."""
import argparse,json,subprocess,tempfile,pathlib
p=argparse.ArgumentParser();p.add_argument('project');p.add_argument('audio');p.add_argument('output');p.add_argument('--scene',type=int,default=0);p.add_argument('--actor',type=int,default=0);p.add_argument('--rhubarb',default='rhubarb');a=p.parse_args()
with tempfile.TemporaryDirectory() as d:
 f=pathlib.Path(d)/'cues.json';subprocess.run([a.rhubarb,'-r','phonetic','-f','json','-o',str(f),a.audio],check=True);c=json.loads(f.read_text())['mouthCues']
 m={'A':'M','B':'E','C':'E','D':'A','E':'O','F':'O','G':'F','H':'E','X':'rest'}
 project=json.loads(pathlib.Path(a.project).read_text());scene=project['scenes'][a.scene];scene['actors'][a.actor]['visemes']=[{'start':v['start'],'end':min(v['end'],scene['duration']),'shape':m.get(v['value'],'rest')} for v in c if v['start']<scene['duration']];pathlib.Path(a.output).write_text(json.dumps(project,ensure_ascii=False,indent=2))
