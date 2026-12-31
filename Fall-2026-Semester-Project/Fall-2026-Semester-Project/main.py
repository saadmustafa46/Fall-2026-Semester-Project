"""Student Result Management System: local web server. Chalane ke liye: python main.py"""
import json
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from database import StudentDB
from grading import calculate

BASE = Path(__file__).parent
DB_PATH = str(BASE / "students.db")


class Handler(BaseHTTPRequestHandler):
    def send(self, body, kind="application/json", status=200):
        self.send_response(status)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            self.send((BASE / "index.html").read_bytes(), "text/html")
        elif self.path == "/api/students":
            rows = StudentDB(DB_PATH).search()
            data = [{"roll": r, "name": n, "program": p, "marks": m} for r, n, p, m in rows]
            self.send(json.dumps(data).encode())
        else:
            self.send(b"{}", status=404)

    def do_POST(self):
        try:
            if self.headers.get_content_type() != "application/json":
                raise ValueError
            item = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            db, roll = StudentDB(DB_PATH), str(item["roll"]).strip()
            if self.path == "/api/delete":
                db.delete(roll)
            else:
                name = str(item["name"]).strip()
                program = str(item["program"]).strip()
                marks = {str(k): float(v) for k, v in dict(item["marks"]).items()}
                calculate(list(marks.values()))  # marks check karta hai
                if not roll or not name or not program:
                    raise ValueError
                db.save(roll, name, program, marks)
            self.send(b"{}")
        except (ValueError, KeyError, TypeError):
            self.send(b'{"error": "invalid data"}', status=400)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
    print("Open: http://127.0.0.1:8000  (band karne ke liye Ctrl+C)")
    webbrowser.open("http://127.0.0.1:8000")
    server.serve_forever()
