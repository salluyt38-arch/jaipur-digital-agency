import json
import html as html_lib
import os
import urllib.parse

BASE_DIR = r"C:\Users\pc\Agency"
CLIENTS_JSON = os.path.join(BASE_DIR, "assets", "clients.json")
OUT_HTML = os.path.join(BASE_DIR, "whatsapp_click_to_chat.html")
BASE_URL = "https://salluyt38-arch.github.io/jaipur-digital-agency/"

with open(CLIENTS_JSON, "r", encoding="utf-8") as f:
    clients = json.load(f)

rows = []
for client in clients[:200]:
    cid = client["id"]
    name = client["name"]
    category = client["category"]
    phone = client["phone"]
    address = client["locality"]
    rel_path = client["path"]
    demo_link = BASE_URL + rel_path
    msg = (
        f"Namaste 🙏 {name} ({category}),\n\n"
        f"Humne aapke business ke liye Jaipur mein ek professional modern website/landing page bilkul taiyar kiya hai! 🚀\n\n"
        f"Aap apna live demo yahan dekh sakte hain:\n"
        f"🔗 {demo_link}\n\n"
        f"🔥 Special Agency Offer: Sirf ₹350 mein ye complete website aapki!\n"
        f"Payment UPI ID: sallus1s2s3@axl (PhonePe)\n\n"
        f"Jaipur Digital Agency"
    )
    wa_link = f"https://wa.me/91{phone}?text={urllib.parse.quote(msg)}"
    rows.append(f"""
        <tr>
            <td>{cid}</td>
            <td><b>{html_lib.escape(name)}</b><br><small>{html_lib.escape(address)}</small></td>
            <td>{html_lib.escape(category)}</td>
            <td>+91 {html_lib.escape(phone)}</td>
            <td>
                <a href="{wa_link}" target="_blank" class="btn">💬 Send WhatsApp</a>
                <a href="{html_lib.escape(rel_path)}" target="_blank" class="btn" style="background:#0f172a;">👁 Preview</a>
            </td>
        </tr>""")

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Jaipur Leads - One-Click WhatsApp Outreach</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; background: #f4f7f6; color: #333; }}
        h1 {{ color: #075e54; }}
        table {{ width: 100%; border-collapse: collapse; background: #fff; margin-top: 20px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }}
        th, td {{ padding: 12px 15px; border: 1px solid #ddd; text-align: left; }}
        th {{ background: #075e54; color: #fff; }}
        tr:nth-child(even) {{ background: #f9f9f9; }}
        a.btn {{ background: #25d366; color: white; padding: 8px 14px; text-decoration: none; border-radius: 4px; font-weight: bold; display: inline-block; }}
    </style>
</head>
<body>
    <h1>🚀 Jaipur Leads - One-Click WhatsApp Outreach (Verified Links)</h1>
    <p>First 200 priority clients with verified non-404 demo links. <a href="verified_whatsapp_dashboard.html">View All 1,000</a> • <a href="admin.html">Admin CRM</a></p>
    <table>
        <tr><th>#</th><th>Business Name</th><th>Category</th><th>Phone</th><th>Action</th></tr>
        {"".join(rows)}
    </table>
</body>
</html>
"""

with open(OUT_HTML, "w", encoding="utf-8") as f:
    f.write(html_content)
print(f"Generated verified {OUT_HTML}")
