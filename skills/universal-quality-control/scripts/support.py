import sys,os,json,hashlib,math,io,contextlib
from pathlib import Path
def require(ok,why):
    if not ok:raise ValueError(why)
def file(s):
    p=(base/s).resolve(strict=True)
    require(base in p.parents and p.is_file(),'expected local file in case folder')
    return p
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1048576),b''):h.update(chunk)
    return h.hexdigest()
def run(fn):
    global base
    details={}
    try:
        require(len(sys.argv)==2,'usage: check.py case.json')
        path=Path(sys.argv[1]).resolve(strict=True)
        base=path.parent
        details['case_sha256']=digest(path)
        config=json.loads(path.read_text(encoding='utf-8'),parse_constant=lambda v:require(False,'nonfinite value'))
        fn(config,details)
    except Exception as e:
        print(json.dumps(dict(status='blocked' if isinstance(e,(ImportError,FileNotFoundError)) else 'fail',error=str(e)[:350],**details)))
        sys.exit(1)
    print(json.dumps(dict(status='pass',**details),allow_nan=False))
def compare(img,c,d):
    from PIL import Image,ImageChops
    require(not file(c['image'] if 'image' in c else c['frame']).samefile(file(c['baseline'])),'baseline must be a separate file')
    other=Image.open(file(c['baseline'])).convert('RGBA')
    img=img.convert('RGBA')
    require(other.size==img.size,'reference size mismatch')
    delta=ImageChops.difference(img,other)
    mask=delta.getchannel(0)
    for i in (1,2,3): mask=ImageChops.lighter(mask,delta.getchannel(i))
    tol=c.get('pixel_tolerance',0)
    limit=c.get('max_changed',0)
    require(type(tol)==int and 0<=tol<255 and 0<=limit<1,'bad pixel limits')
    d['fraction_changed']=sum(mask.histogram()[tol+1:])/(img.width*img.height)
    require(d['fraction_changed']<=limit,'visual difference exceeds allowance')

def replay(c,d,kind):
    report=json.loads(file(c['report']).read_text(encoding='utf-8'))
    require(report['kind']==kind and report['status']=='pass','no passing browser run')
    require(report['case']==c['case'],'different run configuration')
    steps=c['case']['steps']
    require(steps and steps[-1][0] in ('path','visible','invalid','text','attr','pixel'),'missing final postcondition')
    require(kind!='game' or any(s[0] in ('key','click') for s in steps),'missing input')
    runs=report['runs']
    require(c["case"]["kind"]==kind and runs and [x['width'] for x in runs]==c['case']['widths'],'missing viewport')
    for r in runs:
        require(r['steps']==len(c['case']['steps']) and r['steps']>0 and r['assertions']>0 and r['errors']==0,'incomplete run')
    d['viewports']=[x['width'] for x in runs]
