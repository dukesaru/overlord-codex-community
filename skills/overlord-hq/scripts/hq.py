"""One local dashboard per invocation. Only expose allowlisted activity fields."""
import argparse, datetime, json, os, re, secrets, sqlite3, time, webbrowser
from contextlib import closing
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

PAGE=Path(__file__).with_name('index.html')
HOME=Path(os.environ.get('CODEX_HOME') or Path.home()/'.codex').resolve()
DEPTS={'gd':'Game development','rd':'Research & development','ad':'Advertising'}
CACHE={}
def clean(v):
    return re.sub(r'[^a-zA-Z0-9 _.-]','',str(v or ''))[:55].strip()
def events(home,path):
    file=Path(path).resolve()
    if not file.is_relative_to(home/'sessions') or file.suffix!='.jsonl':return {}
    stat=file.stat()
    key=(file,stat.st_size,stat.st_mtime_ns)
    if key in CACHE:return CACHE[key]
    data={}
    with file.open('rb') as f:
        offset=max(0,stat.st_size-4194304)
        f.seek(offset)
        if offset:f.readline(4194304)
        for line in f.read(4194304).splitlines():
            if b'event_msg' not in line:continue
            try:
                row=json.loads(line)
                if row['type']!='event_msg':continue
                p=row['payload']
                kind=p['type']
                ts=datetime.datetime.fromisoformat(row['timestamp'].replace('Z','+00:00')).timestamp()
                if kind in ('task_started','task_complete','turn_aborted','task_aborted','turn_failed'):
                    data['state']={'task_started':'Working','task_complete':'Done','turn_failed':'Failed'}.get(kind,'Stopped')
                if kind=='token_count':
                    usage=p['info']['total_token_usage']
                    for field in ('total_tokens','cached_input_tokens','input_tokens','output_tokens'):
                        if type(usage.get(field)) is int:data[field]=usage[field]
                data['time']=int(ts)
            except (ValueError,KeyError,TypeError,AttributeError):continue
    if len(CACHE)>128:CACHE.clear()
    CACHE[key]=data
    return data

def observe(home,thread,task=''):
    files=sorted(home.glob('state_[0-9]*.sqlite'),key=lambda x:x.stat().st_mtime,reverse=True)
    if not files or not thread:raise ValueError('Missing local telemetry')
    with closing(sqlite3.connect(files[0].as_uri()+'?mode=ro',uri=True,timeout=.4)) as db:
        db.execute('PRAGMA query_only=ON')
        rows=db.execute("""WITH RECURSIVE team(id) AS (SELECT ? UNION
           SELECT child_thread_id FROM thread_spawn_edges JOIN team ON parent_thread_id=team.id)
           SELECT t.id,t.agent_path,t.agent_role,t.agent_nickname,t.tokens_used,t.rollout_path,t.updated_at
           FROM team JOIN threads t ON team.id=t.id ORDER BY t.id=? DESC,t.updated_at DESC""",(thread,thread)).fetchall()
    if not rows or rows[0][0]!=thread:raise ValueError('Unknown thread')
    agents=[]
    for ident,path,role,nick,tokens,log,updated in rows:
        root=ident==thread
        try:d=events(home,log)
        except (OSError,TypeError,RuntimeError):d={}
        state=d.get('state','Unknown')
        stamp=d.get('time',updated)
        if state=='Working' and time.time()-stamp>180:state='Quiet'
        label=clean((path or '').split('/')[-1])
        role=clean(role)
        dept=DEPTS.get(role.partition('_')[0],DEPTS.get(label.partition('_')[0],'Operations'))
        job=re.sub('^(gd|rd|ad)_','',label or role).replace('_',' ').capitalize()
        agents.append(dict(name='Overlord' if root else clean(nick) or job or 'Agent',
            task=(clean(task) or 'Coordination') if root else job or 'Assignment unavailable',
            role='Lead' if root else role or 'General',dept=dept,state=state,time=stamp,
            tokens=d.get('total_tokens',tokens if tokens else None),cached=d.get('cached_input_tokens'),
            inputs=d.get('input_tokens'),outputs=d.get('output_tokens')))
    return dict(agents=agents,at=int(time.time()))

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--task',default='')
    p.add_argument('--open',action='store_true')
    p.add_argument('--snapshot',type=Path)
    args=p.parse_args()
    def read():
        try:return observe(HOME,os.environ.get('CODEX_THREAD_ID'),args.task)
        except (sqlite3.Error,OSError,ValueError):return dict(agents=[],at=int(time.time()))
    page=PAGE.read_text(encoding='utf8')
    if args.snapshot:
        with args.snapshot.open('x',encoding='utf8') as f:
            f.write(page.replace('/*SNAPSHOT*/null',json.dumps(read()).replace('<',r'\u003c')))
        return
    route='/'+secrets.token_urlsafe(24)+'/'
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args):pass
        def do_GET(self):
            if self.headers.get('Host')!=address or self.path not in (route,route+'data'):
                self.send_error(404);return
            server.last=time.monotonic()
            html=self.path==route
            body=(page if html else json.dumps(read())).encode()
            self.send_response(200)
            self.send_header('Cache-Control','no-store')
            self.send_header('Referrer-Policy','no-referrer')
            self.send_header('Content-Security-Policy',"default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'")
            self.send_header('Content-Type',('text/html' if html else 'application/json')+'; charset=utf-8')
            self.send_header('Content-Length',str(len(body)))
            self.end_headers()
            self.wfile.write(body)
    with HTTPServer(('127.0.0.1',0),Handler) as server:
        server.timeout=3
        server.last=time.monotonic()
        address='127.0.0.1:'+str(server.server_port)
        url='http://'+address+route
        print(url,flush=True)
        if args.open:webbrowser.open(url)
        while time.monotonic()-server.last<900:server.handle_request()
if __name__=='__main__':main()
