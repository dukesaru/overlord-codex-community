import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'universal-quality-control/scripts'))
from support import *
def test(c,d):
    require(c.get('claims') or c.get('variants'),'no research checks')
    ids={}
    for s in c.get('sources',[]):
        key=s['id']
        require(key.strip() and key not in ids and s['origin'].strip(),'duplicate or empty source')
        path=file(s['file'])
        require(digest(path)==s['sha256'],'source revision mismatch')
        ids[key]=path
    d['claims']=0
    for row in c.get('claims',[]):
        require(row['claim'].strip() and row['evidence'],'untraced claim')
        for e in row['evidence']:
            lines=ids[e['source']].read_text(encoding='utf-8').splitlines()
            start,end=e['lines']
            require(1<=start<=end<=len(lines),'invalid locator')
            require(e['excerpt'].strip() and e['excerpt'] in '\n'.join(lines[start-1:end]),'excerpt not found at locator')
        d['claims']+=1
    if 'variants' in c:
        v=c['variants']
        require(len(v)>=2 and len(set(x['id'] for x in v))==len(v),'need distinct variants')
        require(v[0]['scenario'].strip() and v[0]['metrics'],'missing comparison criteria')
        d['comparison']={}
        for x in v:
            require(x['id'].strip() and x['scenario']==v[0]['scenario'] and x['metrics'].keys()==v[0]['metrics'].keys(),'incomparable scenarios or metrics')
            require(file(x['artifact']).stat().st_size>0,'empty prototype artifact')
            for m,n in x['metrics'].items():
                require(m.strip() and type(n) in (int,float) and math.isfinite(n),'invalid metric')
            d['comparison'][x['id']]={m:n-v[0]['metrics'][m] for m,n in x['metrics'].items()}
run(test)
