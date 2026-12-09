import http.server
import socketserver
import json
import urllib.parse
import os
import datetime
import threading
import time

PORT = 9000
DIRECTORY = r"C:\Users\pc\Agency"

agent_state = {
    "status": "idle",
    "current_task": None,
    "progress": 0,
    "logs": ["[INFO] Apex Real-Time Worker Agent initialized. Ready to work for Saallu."]
}

def run_background_task(task_name, total_steps=10):
    global agent_state
    agent_state["status"] = "running"
    agent_state["current_task"] = task_name
    agent_state["progress"] = 0
    agent_state["logs"].append(f"[START] Executing task: {task_name}")
    
    for i in range(1, total_steps + 1):
        time.sleep(1)
        pct = int((i / total_steps) * 100)
        agent_state["progress"] = pct
        agent_state["logs"].append(f"[PROGRESS] {task_name} -> {pct}% completed...")
    
    agent_state["logs"].append(f"[SUCCESS] Task completed: {task_name}")
    agent_state["status"] = "idle"
    agent_state["current_task"] = None

class ApexAgentHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def do_GET(self):
        parsed_url = urllib.parse.urlparse(self.path)
        if parsed_url.path == "/api/status":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(agent_state).encode("utf-8"))
        elif parsed_url.path == "/api/run":
            params = urllib.parse.parse_qs(parsed_url.query)
            task_name = urllib.parse.unquote(params.get("task", ["General Task"])[0])
            
            if agent_state["status"] == "idle":
                t = threading.Thread(target=run_background_task, args=(task_name,))
                t.start()
                response = {"status": "started", "task": task_name}
            else:
                response = {"status": "busy", "message": "Agent is already running a task!"}
                
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(response).encode("utf-8"))
        else:
            super().do_GET()

class ThreadingTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True

print(f"🚀 Apex Real-Time Worker Agent running at http://localhost:{PORT}")
with ThreadingTCPServer(("", PORT), ApexAgentHandler) as httpd:
    httpd.serve_forever()
