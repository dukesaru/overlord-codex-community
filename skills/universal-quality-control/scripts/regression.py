"""Run scoped fixture regressions. Browser actions themselves run in browser.html."""
import subprocess,tempfile,sys,json,hashlib
from pathlib import Path
from support import require
base=Path(__file__).resolve().parents[2]
def check(name,c,want='pass'):
    f=d/'case.json'
    f.write_text(json.dumps(c))
    proc=subprocess.run([sys.executable,base/(name+'-testing')/'scripts/check.py',f],capture_output=True,text=True)
    if not proc.stdout:raise RuntimeError(proc.stderr)
    result=json.loads(proc.stdout)
    if want=='pass':require(result['status']=='pass' and proc.returncode==0,str(result))
    else:require(result['status']=='fail' and proc.returncode==1 and want in result['error'],str(result))
    print(name,want,'OK')
def route(*values):
    return subprocess.check_output([sys.executable,Path(__file__).with_name('select_checks.py'),*values],text=True).split()
def main():
    from PIL import Image
    from imageio_ffmpeg import get_ffmpeg_exe
    require(not route() and route('form','responsive')==['website-testing'],'routing')
    require(len(route('movement','game-frame','branding','audio','trace'))==4,'duplicate route')
    print('selective routing OK')
    for name,color in [('reference','red'),('one','red'),('two','blue')]:
        Image.new('RGB',(12,12),color).save(d/(name+'.png'))
    b=dict(image='one.png',format='PNG',size=[12,12],swatches=[[1,1,'red',0]],baseline='reference.png')
    check('brand-export',b)
    check('brand-export',dict(b,baseline='one.png'),'separate file')
    check('brand-export',dict(b,size=[10,10]),'size mismatch')
    check('brand-export',dict(b,image='two.png'),'swatch mismatch')
    check('brand-export',dict(b,baseline='two.png'),'visual difference')
    for kind,name in [('game','gameplay'),('web','website')]:
        c=dict(kind=kind,widths=[400],steps=[['click','button'],['text','p','OK']])
        rep=dict(case=c,status='pass',kind=kind,runs=[dict(width=400,steps=2,assertions=1,errors=0)])
        f=d/'replay.json';f.write_text(json.dumps(rep))
        case=dict(case=c,report=f.name)
        if kind=='game':case.update(frame='one.png',baseline='reference.png')
        check(name,case)
        if kind=='game':check(name,dict(case,frame='two.png'),'visual difference')
        c['steps'].reverse();f.write_text(json.dumps(rep))
        check(name,case,'missing final postcondition')
        c['steps'].reverse()
        rep['runs'][0]['steps']=1;f.write_text(json.dumps(rep))
        check(name,case,'incomplete run')
    src=d/'source.txt';src.write_text('Notes\nTen signups.\n')
    s=dict(id='S',file=src.name,origin='fixture',sha256=hashlib.sha256(src.read_bytes()).hexdigest())
    e=dict(source='S',lines=[2,2],excerpt='Ten signups.')
    x=dict(sources=[s],claims=[dict(claim='10 signups',evidence=[e])],variants=[dict(id=n,scenario='first session',artifact=n+'.png',metrics={'steps':i}) for i,n in enumerate(['one','two'])])
    check('research-prototype',x)
    e['lines']=[1,1];check('research-prototype',x,'excerpt not found')
    e['lines']=[2,2];x['variants'][1]['scenario']='return';check('research-prototype',x,'incomparable')
    src.write_text('different version');check('research-prototype',x,'revision mismatch')
    for n,v,a in [('ok','testsrc2','sine'),('silent','testsrc2','anullsrc'),('frozen','color=blue','sine')]:
        f=d/(n+'.mp4')
        subprocess.run([get_ffmpeg_exe(),'-loglevel','error','-f','lavfi','-i',v,'-f','lavfi','-i',a,'-t','2','-c:v','libx264','-c:a','aac',f],check=True)
        check('video-playback',dict(video=f.name,seconds=[1.8,2.3],mean_dbfs=[-40,-8],max_dbfs=[-28,-1],min_unique=2),dict(ok='pass',silent='volume outside',frozen='insufficient frame')[n])
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        main()
