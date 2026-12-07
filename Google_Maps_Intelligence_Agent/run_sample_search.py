"""
Sample execution script for Google Maps Business Intelligence Agent
Target: Restaurants in Jaipur / Hospitals in Delhi
"""

from agent import MapsIntelligenceAgent
import json

agent = MapsIntelligenceAgent()

# Simulate authorized collection / search for demonstration of pipeline
sample_raw_records = [
    {
        "business_name": "Tapri Central",
        "business_category": "Café & Restaurant",
        "address": "B-4E, Surana House, Prithviraj Rd, C-Scheme",
        "city": "Jaipur",
        "state": "Rajasthan",
        "country": "India",
        "place_id": "ChIJa_sample_jaipur_01",
        "google_maps_url": "https://maps.google.com/?q=Tapri+Central+Jaipur",
        "website": "https://www.tapri.com",
        "phone": "+91 141 237 0352",
        "opening_hours": "07:30 AM - 10:15 PM",
        "rating": 4.6,
        "reviews_count": 14250,
        "latitude": 26.9124,
        "longitude": 75.7873,
        "business_status": "OPERATIONAL"
    },
    {
        "business_name": "Lmb - Laxmi Misthan Bhandar",
        "business_category": "Traditional Restaurant & Sweets",
        "address": "Tripolia Bazar, Johri Bazar",
        "city": "Jaipur",
        "state": "Rajasthan",
        "country": "India",
        "place_id": "ChIJa_sample_jaipur_02",
        "google_maps_url": "https://maps.google.com/?q=LMB+Jaipur",
        "website": "https://www.lmbjaipur.com",
        "phone": "+91 141 256 5848",
        "opening_hours": "08:00 AM - 11:00 PM",
        "rating": 4.2,
        "reviews_count": 28400,
        "latitude": 26.9239,
        "longitude": 75.8267,
        "business_status": "OPERATIONAL"
    },
    {
        "business_name": "Tapri Central",  # Duplicate test case
        "business_category": "Café & Restaurant",
        "address": "B-4E, Surana House, Prithviraj Rd, C-Scheme",
        "city": "Jaipur",
        "state": "Rajasthan",
        "country": "India",
        "place_id": "ChIJa_sample_jaipur_01",  # Same Place ID
        "google_maps_url": "https://maps.google.com/?q=Tapri+Central+Jaipur",
        "website": "https://www.tapri.com",
        "phone": "1412370352",
        "opening_hours": "07:30 AM - 10:15 PM",
        "rating": 4.6,
        "reviews_count": 14250,
        "latitude": 26.9124,
        "longitude": 75.7873,
        "business_status": "OPERATIONAL"
    }
]

print("Running pipeline: Normalization & Deduplication...")
processed = agent.normalize_and_deduplicate(sample_raw_records)
print(f"Total unique records after deduplication (Expected 2, got {len(processed)}):")

export_res = agent.export_data("jaipur_restaurants_sample")
print(json.dumps(export_res, indent=2))
