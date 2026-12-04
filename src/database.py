import sqlite3


connection = sqlite3.connect("health.db")

connection.execute("""
                   CREATE TABLE IF NOT EXISTS system_metrics (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   timestamp TEXT,
                   cpu REAL,
                   memory REAL,
                   disk REAL,
                   network REAL
                   )
                   """)

connection.close()

print("테이블 생성 완료")

def save_metrics(cpu, memory, disk, network):
    connection = sqlite3.connect("health.db")

    connection.execute(
        """
INSERT INTO system_metrics (timestamp, cpu, memory, disk, network)
VALUES (datetime('now', 'localtime'), ?, ?, ?, ?)
""",
(cpu, memory, disk, network)
    )
    connection.commit()
    connection.close()

def get_recent_metrics(limit=30):
    connection = sqlite3.connect("health.db")

    rows = connection.execute(
        """
        SELECT timestamp, cpu, memory, disk, network
        FROM system_metrics
        ORDER BY id DESC
        LIMIT ?
        """,
        (limit,)
    ).fetchall()

    connection.close()

    rows.reverse()

    return rows

def get_metrics_by_time(start_time, end_time):
    connection = sqlite3.connect("health.db")

    rows = connection.execute(
        """
        SELECT timestamp, cpu, memory, disk, network
        FROM system_metrics
        WHERE timestamp BETWEEN ? AND ?
        ORDER BY timestamp ASC
        """,
        (start_time, end_time)
    ).fetchall()

    connection.close()

    return rows