import json
import os

BASE_DIR = r"C:\Users\pc\Agency"
CLIENTS_JSON = os.path.join(BASE_DIR, "assets", "clients.json")
LOG_PATH = os.path.join(BASE_DIR, "14_Worklog", "WhatsApp_Dispatch_Log.txt")
BASE_URL = "https://salluyt38-arch.github.io/jaipur-digital-agency/"


def start_dispatch():
    with open(CLIENTS_JSON, "r", encoding="utf-8") as f:
        clients = json.load(f)

    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
    with open(LOG_PATH, mode="w", encoding="utf-8") as log:
        log.write("WhatsApp Dispatch Log - Jaipur Digital Agency (Verified Links)\n")
        log.write("=" * 60 + "\n")
        for c in clients:
            demo_link = BASE_URL + c["path"]
            msg = (
                f"Namaste 🙏 {c['name']} ({c['category']}),\n\n"
                f"Humne aapke business ke liye Jaipur mein ek professional modern website/landing page bilkul taiyar kiya hai! 🚀\n\n"
                f"Aap apna live demo yahan dekh sakte hain:\n"
                f"🔗 {demo_link}\n\n"
                f"🔥 Special Agency Offer: Sirf ₹350 mein ye complete website aapki!\n"
                f"Payment UPI ID: sallus1s2s3@axl (PhonePe)\n\n"
                f"Call/WhatsApp: +91 {c['phone']}\nJaipur Digital Agency"
            )
            log.write(f"[{c['id']}/1000] {c['name']} ({c['category']}) at +91 {c['phone']}\n")
            log.write(f"Demo URL: {demo_link}\n{msg}\n" + "-" * 30 + "\n")

    print(f"Updated WhatsApp dispatch preview log for {len(clients)} clients")


if __name__ == "__main__":
    start_dispatch()
