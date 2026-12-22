import sys,sqlite3,tempfile,json,datetime,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'skills/overlord-hq/scripts'))
import hq
with tempfile.TemporaryDirectory() as d:
    root=Path(d).resolve()
    (root/'sessions').mkdir()
    db=sqlite3.connect(root/'state_5.sqlite')
    db.executescript('create table threads(id,agent_path,agent_role,agent_nickname,tokens_used,rollout_path,updated_at);create table thread_spawn_edges(parent_thread_id,child_thread_id,status);')
    for i,role in enumerate(['lead','gd_combat','ad_art','rd_discovery_manager','unrelated']):
        log=root/'sessions'/f'{i}.jsonl'
        db.execute('insert into threads values(?,?,?,?,?,?,?)',(i,role,role,'Alice',123,str(log),int(time.time())))
        if 0<i<4:db.execute('insert into thread_spawn_edges values(?,?,?)',(i-1,i,'open'))
        def event(k):return json.dumps(dict(type='event_msg',timestamp=datetime.datetime.now(datetime.timezone.utc).isoformat(),payload=dict(type=k,text='SECRET')))+'\n'
        log.write_text(event('task_started'))
    db.commit()
    def read():return hq.observe(root,1)
    a=read()
    assert len(a['agents'])==3 and 'SECRET' not in str(a) and 'unrelated' not in str(a)
    assert a['agents'][1]['dept']=='Advertising'
    (root/'sessions/2.jsonl').write_text(event('task_complete'))
    assert read()['agents'][1]['state']=='Done'
    assert not hq.events(root,root/'outside.jsonl')
    db.close()
    print('PASS scoped tree, department, redaction, completion, external path exclusion')
