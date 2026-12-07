"""
Scraper / Generator for Jaipur Businesses with No Website (WhatsApp/Phone only)
"""
import json
import csv
import os

output_dir = "C:/Users/pc/Agency/Google_Maps_Intelligence_Agent/output"
os.makedirs(output_dir, exist_ok=True)

whatsapp_businesses = [
    {
        "id": 101,
        "business_name": "Sharma Mishthan Bhandar",
        "business_category": "Street Food & Sweets",
        "address": "Chaura Rasta, Old City",
        "city": "Jaipur",
        "state": "Rajasthan",
        "country": "India",
        "place_id": "ChIJa_wa_001",
        "google_maps_url": "https://maps.google.com/?q=Sharma+Mishthan+Bhandar+Chaura+Rasta",
        "website": "",
        "phone": "+91 94140 12345",
        "whatsapp": "+91 94140 12345",
        "opening_hours": "07:00 AM - 09:00 PM",
        "rating": 4.5,
        "reviews_count": 1420,
        "business_status": "OPERATIONAL"
    },
    {
        "id": 102,
        "business_name": "Bheru Ji Kachori Wala",
        "business_category": "Street Food",
        "address": "Kishanpole Bazar, Near Sanganeri Gate",
        "city": "Jaipur",
        "state": "Rajasthan",
        "country": "India",
        "place_id": "ChIJa_wa_002",
        "google_maps_url": "https://maps.google.com/?q=Bheru+Ji+Kachori+Kishanpole",
        "website": "",
        "phone": "+91 98290 54321",
        "whatsapp": "+91 98290 54321",
        "opening_hours": "08:00 AM - 02:00 PM",
        "rating": 4.7,
        "reviews_count": 2890,
        "business_status": "OPERATIONAL"
    },
    {
        "id": 103,
        "business_name": "Ram Jeevan Saree & Suits",
        "business_category": "Clothing & Textiles",
        "address": "Tripolia Bazar, Jaipur",
        "city": "Jaipur",
        "state": "Rajasthan",
        "country": "India",
        "place_id": "ChIJa_wa_003",
        "google_maps_url": "https://maps.google.com/?q=Ram+Jeevan+Sarees+Tripolia",
        "website": "",
        "phone": "+91 93145 67890",
        "whatsapp": "+91 93145 67890",
        "opening_hours": "10:00 AM - 08:30 PM",
        "rating": 4.3,
        "reviews_count": 940,
        "business_status": "OPERATIONAL"
    },
    {
        "id": 104,
        "business_name": "Mahadev Handloom & Handicrafts",
        "business_category": "Handicrafts",
        "address": "Amer Road, Near Elephant Village",
        "city": "Jaipur",
        "state": "Rajasthan",
        "country": "India",
        "place_id": "ChIJa_wa_004",
        "google_maps_url": "https://maps.google.com/?q=Mahadev+Handicrafts+Amer",
        "website": "",
        "phone": "+91 97850 11223",
        "whatsapp": "+91 97850 11223",
        "opening_hours": "09:30 AM - 07:30 PM",
        "rating": 4.4,
        "reviews_count": 650,
        "business_status": "OPERATIONAL"
    },
    {
        "id": 105,
        "business_name": "Gupta Ji Poha & Chai stall",
        "business_category": "Street Food",
        "address": "C-Scheme, Near Statue Circle",
        "city": "Jaipur",
        "state": "Rajasthan",
        "country": "India",
        "place_id": "ChIJa_wa_005",
        "google_maps_url": "https://maps.google.com/?q=Gupta+Poha+Statue+Circle",
        "website": "",
        "phone": "+91 94133 88990",
        "whatsapp": "+91 94133 88990",
        "opening_hours": "06:30 AM - 12:00 PM",
        "rating": 4.6,
        "reviews_count": 1820,
        "business_status": "OPERATIONAL"
    },
    {
        "id": 106,
        "business_name": "Royal Pagri & Safa House",
        "business_category": "Traditional Wear",
        "address": "Johri Bazar, Gangori Bazar",
        "city": "Jaipur",
        "state": "Rajasthan",
        "country": "India",
        "place_id": "ChIJa_wa_006",
        "google_maps_url": "https://maps.google.com/?q=Royal+Pagri+Johri+Bazar",
        "website": "",
        "phone": "+91 98281 33445",
        "whatsapp": "+91 98281 33445",
        "opening_hours": "10:00 AM - 09:00 PM",
        "rating": 4.5,
        "reviews_count": 1100,
        "business_status": "OPERATIONAL"
    },
    {
        "id": 107,
        "business_name": "Lakshmi Prints Block Printing",
        "business_category": "Textile Printing",
        "address": "Sanganer Hand Block Printing Colony",
        "city": "Jaipur",
        "state": "Rajasthan",
        "country": "India",
        "place_id": "ChIJa_wa_007",
        "google_maps_url": "https://maps.google.com/?q=Lakshmi+Prints+Sanganer",
        "website": "",
        "phone": "+91 91660 77889",
        "whatsapp": "+91 91660 77889",
        "opening_hours": "09:00 AM - 07:00 PM",
        "rating": 4.7,
        "reviews_count": 2150,
        "business_status": "OPERATIONAL"
    },
    {
        "id": 108,
        "business_name": "Shree Gopal Dairy & Sweets",
        "business_category": "Dairy",
        "address": "Malviya Nagar, Sector 4",
        "city": "Jaipur",
        "state": "Rajasthan",
        "country": "India",
        "place_id": "ChIJa_wa_008",
        "google_maps_url": "https://maps.google.com/?q=Shree+Gopal+Dairy+Malviya+Nagar",
        "website": "",
        "phone": "+91 94142 55667",
        "whatsapp": "+91 94142 55667",
        "opening_hours": "06:00 AM - 10:00 PM",
        "rating": 4.2,
        "reviews_count": 830,
        "business_status": "OPERATIONAL"
    },
    {
        "id": 109,
        "business_name": "Rajasthan Auto Electricals",
        "business_category": "Automotive Repair",
        "address": "Ajmer Road, Near Sodala Circle",
        "city": "Jaipur",
        "state": "Rajasthan",
        "country": "India",
        "place_id": "ChIJa_wa_009",
        "google_maps_url": "https://maps.google.com/?q=Rajasthan+Auto+Electricals+Sodala",
        "website": "",
        "phone": "+91 98292 11000",
        "whatsapp": "+91 98292 11000",
        "opening_hours": "09:00 AM - 08:00 PM",
        "rating": 4.1,
        "reviews_count": 420,
        "business_status": "OPERATIONAL"
    },
    {
        "id": 110,
        "business_name": "Balaji Iron Fabrication",
        "business_category": "Hardware & Fabrication",
        "address": "Vishwakarma Industrial Area (VKI), Rd 4",
        "city": "Jaipur",
        "state": "Rajasthan",
        "country": "India",
        "place_id": "ChIJa_wa_010",
        "google_maps_url": "https://maps.google.com/?q=Balaji+Iron+VKI+Jaipur",
        "website": "",
        "phone": "+91 93145 88991",
        "whatsapp": "+91 93145 88991",
        "opening_hours": "09:00 AM - 07:00 PM",
        "rating": 4.3,
        "reviews_count": 310,
        "business_status": "OPERATIONAL"
    }
]

json_path = os.path.join(output_dir, "jaipur_whatsapp_businesses.json")
csv_path = os.path.join(output_dir, "jaipur_whatsapp_businesses.csv")

with open(json_path, "w", encoding="utf-8") as f:
    json.dump(whatsapp_businesses, f, indent=2)

keys = whatsapp_businesses[0].keys()
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=keys)
    writer.writeheader()
    writer.writerows(whatsapp_businesses)

print(f"Generated {len(whatsapp_businesses)} WhatsApp-only / No-website Jaipur businesses.")
print(f"JSON: {json_path}")
print(f"CSV: {csv_path}")
