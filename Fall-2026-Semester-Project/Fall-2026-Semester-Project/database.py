"""SQLite database: student records save, search aur delete karna."""
import json
import sqlite3


class StudentDB:
    def __init__(self, path="students.db"):
        self.conn = sqlite3.connect(path)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS records ("
            "roll TEXT PRIMARY KEY, name TEXT, program TEXT, marks TEXT)"
        )

    def save(self, roll, name, program, marks):
        """marks: {subject: number}. Same roll number ho to update."""
        with self.conn:
            self.conn.execute(
                "INSERT OR REPLACE INTO records VALUES (?, ?, ?, ?)",
                (roll, name, program, json.dumps(marks)),
            )

    def delete(self, roll):
        with self.conn:
            self.conn.execute("DELETE FROM records WHERE roll = ?", (roll,))

    def search(self, text=""):
        like = f"%{text}%"
        rows = self.conn.execute(
            "SELECT * FROM records WHERE roll LIKE ? OR name LIKE ? ORDER BY roll",
            (like, like),
        )
        return [(r, n, p, json.loads(m)) for r, n, p, m in rows]
