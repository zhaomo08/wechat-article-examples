"""SQLite 教学实验：两个编辑者从同一版本开始，第二次保存发生冲突。"""
import sqlite3, json, platform

def run(protected):
    db = sqlite3.connect(':memory:')
    db.execute('CREATE TABLE config (id INTEGER PRIMARY KEY, body TEXT, version INTEGER)')
    db.execute('INSERT INTO config VALUES (1, ?, 4)', ('limit=100',))
    a = db.execute('SELECT body, version FROM config WHERE id=1').fetchone()
    b = db.execute('SELECT body, version FROM config WHERE id=1').fetchone()
    def save(body, base):
        if protected:
            c = db.execute('UPDATE config SET body=?, version=version+1 WHERE id=1 AND version=?', (body, base))
        else:
            c = db.execute('UPDATE config SET body=?, version=version+1 WHERE id=1', (body,))
        return c.rowcount
    first = save('limit=200', a[1])
    second = save('limit=150', b[1])
    final = db.execute('SELECT body, version FROM config WHERE id=1').fetchone()
    assert first == 1
    assert (second, final) == ((0, ('limit=200',5)) if protected else (1, ('limit=150',6)))
    return {'version_check':protected,'first_rows':first,'stale_rows':second,'final_body':final[0],'final_version':final[1]}
print(json.dumps({'python':platform.python_version(),'sqlite':sqlite3.sqlite_version,'cases':[run(False),run(True)]},indent=2))
