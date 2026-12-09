import http.server
import socketserver
import json
import urllib.parse
import os
import datetime

PORT = 9000
DIRECTORY = r"C:\Users\pc\Agency"

class ApexHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def do_GET(self):
        if self.path == "/api/status":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            status = {
                "status": "online",
                "time": str(datetime.datetime.now()),
                "active_agents": 7,
                "leads_loaded": 5000,
                "platform": "Apex Terminal Agent v1.0",
                "active_tasks": ["WhatsApp Outreach", "Gmail Campaign", "Live Lead Monitor"]
            }
            self.wfile.write(json.dumps(status).encode("utf-8"))
        else:
            super().do_GET()

print(f"🚀 Apex Real-Time Agent Server running at http://localhost:{PORT}")
with socketserver.TCPServer(("", PORT), ApexHandler) as httpd:
    httpd.serve_forever()
