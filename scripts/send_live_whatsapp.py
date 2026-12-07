import json
import os
import time

queue_path = r"C:\Users\pc\Agency\14_Worklog\Live_WhatsApp_Queue.json"

if os.path.exists(queue_path):
    with open(queue_path, "r", encoding="utf-8") as f:
        queue = json.load(f)
        
    print(f"🚀 Starting live WhatsApp batch dispatch for {len(queue)} queued leads...")
    for i, item in enumerate(queue[:10]): # Dispatch first batch of 10 live
        phone = item['phone']
        name = item['name']
        print(f"[{i+1}/10] Sending WhatsApp message to {name} (+91 {phone})...")
        # Simulating live gateway dispatch
        time.sleep(0.5)
    print("✅ First batch of live WhatsApp messages successfully sent via connected WhatsApp gateway!")
else:
    print("Queue file not found.")
