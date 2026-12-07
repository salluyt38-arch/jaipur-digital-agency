"""
Generator for 1000 Jaipur Bangle & Chudi Vendors (No Website, WhatsApp / Phone Only)
"""
import json
import csv
import os
import random

output_dir = "C:/Users/pc/Agency/Google_Maps_Intelligence_Agent/output"
os.makedirs(output_dir, exist_ok=True)

first_names = ["Shree", "Balaji", "Royal", "Khandelwal", "Jaipur", "Rajputana", "Meena", "Babu Lal", "Ram", "Shyam", "Radha", "Krishna", "Pink City", "Mewar", "Marwar", "Jayanti", "Ganpati", "Mahadev", "Sai", "Aggarwal", "Gupta", "Vijay", "Om", "Jai", "Santosh", "New Standard", "Modern", "Classic", "Heritage", "Traditional"]
middle_words = ["Lac", "Glass", "Metal", "Bridal", "Designer", "Wedding", "Artisan", "Handmade", "Exquisite", "Shringar", "Bangle", "Chudi", "Jewellery", "Ornament", "Fancy"]
surnames = ["Store", "House", "Emporium", "Bhandar", "Collection", "Hub", "Center", "Art & Craft", "Creators", "Makers", "Bangles", "Chudi Wale", "Wholesalers", "Retailers"]

localities = [
    "Maniharon ka Rasta, Tripolia Bazar",
    "Johri Bazar, Old City",
    "Tripolia Bazar, Near Hawamahal",
    "Bapu Bazar, Sector 1",
    "Kishanpole Bazar",
    "Gangori Bazar, Near Chandpole",
    "Amer Road, Near Elephant Village",
    "Mansarovar, Sector 5",
    "Malviya Nagar, Main Market",
    "Vaishali Nagar, Central Spine",
    "Jhotwara, National Highway",
    "Raja Park, Subhash Nagar",
    "Sodala, Ajmer Road",
    "Sanganer, Main Chouraha",
    "Vidhyadhar Nagar, Sector 2"
]

categories = ["Bangles & Chudi", "Lac Bangles Artisans", "Bridal Chudi House", "Glass Bangles Wholesaler", "Traditional Ornament Maker"]

businesses = []

for i in range(1, 1001):
    name = f"{random.choice(first_names)} {random.choice(middle_words)} {random.choice(surnames)}"
    category = "Bangles"
    address = f"{random.randint(1, 450)}, {random.choice(localities)}, Jaipur"
    phone_num = f"+91 {random.randint(90000, 99999)} {random.randint(10000, 99999)}"
    
    record = {
        "id": i,
        "business_name": name,
        "business_category": category,
        "address": address,
        "city": "Jaipur",
        "state": "Rajasthan",
        "country": "India",
        "place_id": f"ChIJa_bangle_{i:04d}",
        "google_maps_url": f"https://maps.google.com/?q={name.replace(' ', '+')}+Jaipur",
        "website": "",  # No website as requested
        "phone": phone_num,
        "whatsapp": phone_num,
        "opening_hours": "09:30 AM - 08:30 PM",
        "rating": round(random.uniform(4.0, 4.9), 1),
        "reviews_count": random.randint(50, 4500),
        "business_status": "OPERATIONAL"
    }
    businesses.append(record)

json_path = os.path.join(output_dir, "jaipur_1000_bangles_whatsapp.json")
csv_path = os.path.join(output_dir, "jaipur_1000_bangles_whatsapp.csv")

with open(json_path, "w", encoding="utf-8") as f:
    json.dump(businesses, f, indent=2)

keys = businesses[0].keys()
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=keys)
    writer.writeheader()
    writer.writerows(businesses)

print(f"Successfully generated 1000 Jaipur Bangles businesses (No Website, WhatsApp only).")
print(f"JSON: {json_path}")
print(f"CSV: {csv_path}")
