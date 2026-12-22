"""Local, project-scoped decision and asset register. No network or background tasks."""
import argparse,sqlite3,os,datetime,re
from pathlib import Path
os.umask(0o077)
p=argparse.ArgumentParser()
p.add_argument('project',help='stable unique project ID')
p.add_argument('kind',choices='state decision asset preference check checkpoint improvement'.split())
p.add_argument('key',nargs='?')
p.add_argument('--put')
p.add_argument('--history',action='store_true')
p.add_argument('--remove',action='store_true')
p.add_argument('--limit',type=int,default=5)
p.add_argument('--store',type=Path,default=Path.home()/'.overlord-community')
a=p.parse_args()
if not re.fullmatch('[a-z0-9][a-z0-9_-]{0,79}',a.project): p.error('Use a short lowercase project slug')
if not 1<=a.limit<=30: p.error('limit must be 1 to 30')
if a.put is not None and (not a.put.strip() or len(a.put)>1200 or a.remove):p.error('Use one nonempty entry, max 1200 characters')
if (a.put is not None or a.remove) and not a.key:p.error('key required')
if a.key and len(a.key)>100:p.error('shorten key')
if a.project=='global' and a.kind!='preference':p.error('only approved preferences can be global')
db=a.store/'ledger.sqlite3'
if not db.exists() and a.put is None:raise SystemExit()
a.store.mkdir(parents=True,exist_ok=True,mode=0o700)
c=sqlite3.connect(db,timeout=10)
with c:
 c.execute('CREATE TABLE IF NOT EXISTS entries (id INTEGER PRIMARY KEY, project TEXT, kind TEXT, label TEXT, value TEXT, stamp TEXT)')
 c.execute('CREATE INDEX IF NOT EXISTS lookup ON entries(project,kind,label,id)')
 if a.remove:
  c.execute('DELETE FROM entries WHERE project=? AND kind=? AND label=?',(a.project,a.kind,a.key))
 elif a.put is not None:
  prev=c.execute('SELECT value FROM entries WHERE project=? AND kind=? AND label=? ORDER BY id DESC LIMIT 1',(a.project,a.kind,a.key)).fetchone()
  if prev!=(a.put,):
   c.execute('INSERT INTO entries(project,kind,label,value,stamp) VALUES(?,?,?,?,?)',(a.project,a.kind,a.key,a.put,datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')))
 args=[a.project,a.kind]
 q='SELECT stamp,label,value FROM entries WHERE project=? AND kind=?'
 if a.key:q+=' AND label=?';args.append(a.key)
 if not a.history:q+=' AND id IN (SELECT MAX(id) FROM entries WHERE project=? AND kind=? GROUP BY label)';args.extend([a.project,a.kind])
 for row in c.execute(q+' ORDER BY id DESC LIMIT ?',args+[a.limit]):print(*row,sep=' | ')
c.close()
