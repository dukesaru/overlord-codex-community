import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'universal-quality-control/scripts'))
from support import *
def test(c,d):
    import subprocess,re
    import imageio_ffmpeg
    clip=file(c['video'])
    d['sha256']=digest(clip)
    args=[imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-nostdin','-nostats','-xerror','-protocol_whitelist','file','-i',str(clip),'-map','0:v:0','-vf','scale=64:36,fps=2,format=gray']
    audio=c.get('audio',True)
    if audio:args+=['-map','0:a:0','-af','volumedetect']
    args+=['-f','null','-','-progress','pipe:1']
    res=subprocess.run(args,capture_output=True,text=True,timeout=300)
    require(res.returncode==0,'decode or required stream failed: '+res.stderr[-180:])
    require('progress=end' in res.stdout,'decode incomplete')
    d['seconds']=int(re.findall(r'out_time_us=(\d+)',res.stdout)[-1])/1000000
    lo,hi=c['seconds']
    require(lo<=d['seconds']<=hi,'duration outside range')
    if audio:
        for k in ['mean','max']:
            val=float(re.findall(k+r'_volume: ([-.0-9]+) dB',res.stderr)[-1])
            d[k+'_dbfs']=val
            lo,hi=c[k+'_dbfs']
            require(lo<=val<=hi,k+' volume outside range')
    raw=subprocess.run(args[:args.index('-vf')]+['-vf','fps=2,scale=32:18','-pix_fmt','gray','-f','rawvideo','pipe:1'],capture_output=True,timeout=300)
    require(raw.returncode==0,'frame sampling failed')
    frames=[raw.stdout[i:i+576] for i in range(0,len(raw.stdout),576)]
    require(frames and len(frames[-1])==576,'no complete samples')
    d['samples']=len(frames)
    d['unique_frames']=len(set(frames))
    d['dark_samples']=sum(sum(x)<576*10 for x in frames)
    require(d['unique_frames']>=c.get('min_unique',1),'insufficient frame variation')
    require(d['dark_samples']<=c.get('max_dark',len(frames)),'too many black samples')
run(test)
