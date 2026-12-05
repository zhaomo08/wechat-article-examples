from pathlib import Path
import subprocess,sys,json,platform
p=Path(__file__).resolve().parent
rows=[]
for name in ['smoke','business']:
    cmd=[sys.executable,'-m','coverage','run','--source=discount','--data-file=.coverage-'+name,'-m','unittest','test_'+name]
    r=subprocess.run(cmd,cwd=p,text=True,capture_output=True)
    print('$ '+' '.join(cmd));print(r.stdout+r.stderr);print('test_exit_code:',r.returncode)
    for args in [['report'],['xml','-o',name+'.xml'],['json','-o',name+'.json']]:
        c=[sys.executable,'-m','coverage',*args[:1],'--data-file=.coverage-'+name,*args[1:]]
        q=subprocess.run(c,cwd=p,text=True,capture_output=True);print(q.stdout+q.stderr);assert q.returncode==0
    data=json.loads((p/(name+'.json')).read_text())
    rows.append({'case':name,'test_exit_code':r.returncode,'line_coverage':data['totals']['percent_covered'],'actual':130,'expected':110 if name=='business' else 'int'})
assert rows[0]['test_exit_code']==0 and rows[1]['test_exit_code']==1
assert all(x['line_coverage']==100 for x in rows)
print(json.dumps({'python':sys.version,'platform':platform.platform(),'results':rows},ensure_ascii=False,indent=2))
(p/'results.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
