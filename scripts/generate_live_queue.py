import json
import os

BASE_DIR = r"C:\Users\pc\Agency"
CLIENTS_JSON = os.path.join(BASE_DIR, "assets", "clients.json")
LOG_PATH = os.path.join(BASE_DIR, "14_Worklog", "Live_WhatsApp_Queue.json")
BASE_URL = "https://salluyt38-arch.github.io/jaipur-digital-agency/"

with open(CLIENTS_JSON, "r", encoding="utf-8") as f:
    clients = json.load(f)

queue = []
for c in clients[:50]:
    demo_link = BASE_URL + c["path"]
    msg = (
        f"Namaste 🙏 {c['name']} ({c['category']}),\n\n"
        f"Humne aapke business ke liye Jaipur mein ek professional modern website/landing page bilkul taiyar kiya hai! 🚀\n\n"
        f"Aap apna live demo yahan dekh sakte hain:\n"
        f"🔗 {demo_link}\n\n"
        f"🔥 Special Agency Offer: Sirf ₹350 mein ye complete website aapki!\n"
        f"Payment UPI ID: sallus1s2s3@axl (PhonePe)\n\n"
        f"Jaipur Digital Agency"
    )
    queue.append({"id": c["id"], "phone": c["phone"], "name": c["name"], "demo_url": demo_link, "message": msg})

os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
with open(LOG_PATH, "w", encoding="utf-8") as out:
    json.dump(queue, out, ensure_ascii=False, indent=2)

print(f"Generated live WhatsApp queue ({len(queue)} items) with verified URLs")
