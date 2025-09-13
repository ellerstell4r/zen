#
# <! plData.py !>
#

import pathlib, sqlite3, json

class PluginData:
    def __init__(self, db_file: pathlib.Path):
        self.db_file = db_file
        self.conn = sqlite3.connect(self.db_file)
        self.cur = self.conn.cursor()
        self.cur.execute("""
        CREATE TABLE IF NOT EXISTS plugin_data (
            key TEXT NOT NULL PRIMARY KEY,
            value TEXT
        )
        """)
        self.conn.commit()

    def get(self, key: str, default=None):
        self.cur.execute("SELECT value FROM plugin_data WHERE key=?", (key,))
        row = self.cur.fetchone()
        if row:
            try:
                return json.loads(row[0])
            except Exception:
                return row[0]
        return default

    def set(self, key: str, value):
        val = json.dumps(value)
        self.cur.execute(
            "INSERT OR REPLACE INTO plugin_data (key, value) VALUES (?, ?)",
            (key, val)
        )
        self.conn.commit()

    def delete(self, key: str):
        self.cur.execute("DELETE FROM plugin_data WHERE key=?", (key,))
        self.conn.commit()

    def all(self) -> dict:
        self.cur.execute("SELECT key, value FROM plugin_data")
        rows = self.cur.fetchall()
        out = {}
        for k, v in rows:
            try:
                out[k] = json.loads(v)
            except Exception:
                out[k] = v
        return out

def setdb(plugin: str) -> PluginData:
    db_file = f"assets/data/{plugin}.sqlite3"
    return PluginData(db_file)
