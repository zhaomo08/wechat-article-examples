from pathlib import Path
import tempfile, subprocess, sqlite3, shutil, sys, platform

def git(p,*args,check=True):
 r=subprocess.run(['git','-C',str(p),*args],capture_output=True,text=True)
 if check and r.returncode: raise RuntimeError(r.stderr)
 return r
print('实验日期：2026-12-01；仅临时教学数据')
print(platform.platform(),sys.version.split()[0],sqlite3.sqlite_version)
print(subprocess.check_output(['git','--version'],text=True).strip())
with tempfile.TemporaryDirectory(prefix='wechat1128-') as td:
 root=Path(td); repo=root/'main';repo.mkdir()
 git(repo,'init','-b','main');git(repo,'config','user.name','Demo');git(repo,'config','user.email','demo@example.invalid')
 (repo/'app.txt').write_text('base\n');git(repo,'add','.');git(repo,'commit','-m','base')
 a=root/'agent-a';b=root/'agent-b'
 git(repo,'worktree','add','-b','task/a',str(a));git(repo,'worktree','add','-b','task/b',str(b))
 (a/'app.txt').write_text('agent A\n');(b/'app.txt').write_text('agent B\n')
 print('WORKTREE main:',(repo/'app.txt').read_text().strip())
 print('WORKTREE A:',(a/'app.txt').read_text().strip())
 print('WORKTREE B:',(b/'app.txt').read_text().strip())
 r=git(repo,'worktree','add',str(root/'duplicate'),'task/a',check=False)
 print('重复检出同一分支 exit:',r.returncode)
 assert r.returncode!=0
 for p in (a,b):git(p,'add','.');git(p,'commit','-m',p.name)
 git(repo,'merge','--ff-only','task/a')
 r=git(repo,'merge','task/b',check=False)
 print('合并同一行的两项修改 exit:',r.returncode)
 print('存在冲突标记:', '<<<<<<<' in (repo/'app.txt').read_text())
 assert r.returncode!=0
 git(repo,'merge','--abort')
 db=root/'live.db'; con=sqlite3.connect(db)
 con.execute('create table items(id integer primary key, note text)');con.commit()
 print('SQLITE journal_mode:',con.execute('pragma journal_mode=wal').fetchone()[0])
 con.execute('pragma wal_autocheckpoint=0')
 con.executemany('insert into items(note) values(?)', [('demo',)]*3);con.commit()
 shutil.copyfile(db,root/'raw.db')
 raw=sqlite3.connect(root/'raw.db');raw_count=raw.execute('select count(*) from items').fetchone()[0];raw.close()
 reader=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True)
 dst=sqlite3.connect(root/'backup.db');reader.backup(dst);dst.close();reader.close()
 restored=sqlite3.connect(root/'backup.db');count=restored.execute('select count(*) from items').fetchone()[0]
 integrity=restored.execute('pragma integrity_check').fetchone()[0]
 print('SQLITE 原库已提交行数:',con.execute('select count(*) from items').fetchone()[0])
 print('SQLITE 只复制主文件行数:',raw_count)
 print('SQLITE backup后重新打开行数:',count)
 print('SQLITE integrity_check:',integrity)
 assert raw_count==0 and count==3 and integrity=='ok'
 restored.close();con.close()
