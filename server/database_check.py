import sqlite3
conn = sqlite3.connect('packets.db')
c = conn.cursor()
c.execute("SELECT * FROM packets")
print(c.fetchall())
conn.close()