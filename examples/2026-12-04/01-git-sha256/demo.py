import tempfile,subprocess,re,platform,json
from pathlib import Path
def run(*args,cwd=None):
 return subprocess.check_output(args,cwd=cwd,text=True).strip()
print(platform.platform())
print(run("git","--version"))
rows=[]
with tempfile.TemporaryDirectory(prefix="wechat-sha-") as tmp:
 for fmt in ["sha1","sha256"]:
  repo=Path(tmp)/fmt
  run("git","init","-q","--object-format="+fmt,str(repo))
  (repo/"hello.txt").write_text("hello\n")
  run("git","add","hello.txt",cwd=repo)
  run("git","-c","user.name=Demo","-c","user.email=demo@example.invalid","-c","commit.gpgsign=false","commit","-qm","demo",cwd=repo)
  oid=run("git","rev-parse","HEAD",cwd=repo)
  row={"format":run("git","rev-parse","--show-object-format",cwd=repo),"oid":oid,"length":len(oid),"legacy_regex":bool(re.fullmatch(r"[0-9a-f]{40}",oid)),"git_verify":run("git","rev-parse","--verify","HEAD^{commit}",cwd=repo)==oid}
  assert len(oid)==({"sha1":40,"sha256":64}[fmt])
  assert row["git_verify"]
  rows.append(row)
print(json.dumps(rows,indent=2))
assert rows[0]["legacy_regex"] and not rows[1]["legacy_regex"]
print("PASS: 40/64 lengths; legacy validator rejects SHA-256; Git resolves both")
