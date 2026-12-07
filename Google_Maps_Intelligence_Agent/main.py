"""
FastAPI Backend for Jaipur Business Intelligence Directory
"""
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
import json
import os
import re

app = FastAPI(title="Jaipur Business Intelligence Directory")

app.mount("/output", StaticFiles(directory="C:/Users/pc/Agency/Google_Maps_Intelligence_Agent/output"), name="output")

DATA_PATH = "C:/Users/pc/Agency/Google_Maps_Intelligence_Agent/output/jaipur_businesses.json"
TEMPLATE_PATH = "C:/Users/pc/Agency/Google_Maps_Intelligence_Agent/templates/dashboard.html"

def load_businesses():
    if not os.path.exists(DATA_PATH):
        return []
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

@app.get("/", response_class=HTMLResponse)
async def dashboard():
    businesses = load_businesses()
    categories = sorted(list(set(b["business_category"] for b in businesses)))
    total = len(businesses)
    cat_counts = {}
    for b in businesses:
        cat_counts[b["business_category"]] = cat_counts.get(b["business_category"], 0) + 1

    with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
        html = f.read()
    
    html = html.replace("{{ total }}", str(total))
    html = html.replace("{{ cat_counts.get('Restaurants', 0) }}", str(cat_counts.get('Restaurants', 0)))
    html = html.replace("{{ cat_counts.get('Hospitals', 0) }}", str(cat_counts.get('Hospitals', 0)))
    html = html.replace("{{ cat_counts.get('Hotels', 0) }}", str(cat_counts.get('Hotels', 0)))
    html = html.replace("{{ cat_counts.get('Software Companies', 0) }}", str(cat_counts.get('Software Companies', 0)))
    
    # Add Bangles stat dynamically if present
    if "Bangles" in cat_counts:
        html = html.replace("Software Companies</div>", f"Software Companies</div>\n            </div>\n            <div class=\"bg-gray-800 rounded-xl p-6\">\n                <div class=\"text-3xl font-bold text-pink-500\">{cat_counts.get('Bangles', 0)}</div>\n                <div class=\"text-gray-400 text-sm mt-1\">Bangles</div>")
    
    # Categories options
    cat_opts = "".join([f'<option value="{c}">{c}</option>' for c in categories])
    html = html.replace('{% for cat in categories %}\n                        <option value="{{ cat }}">{{ cat }}</option>\n                        {% endfor %}', cat_opts)
    
    # Cards
    cards = ""
    for b in businesses:
        web_link = f'<a href="{b["website"]}" target="_blank" class="text-indigo-400 hover:text-indigo-300 text-sm transition-colors flex items-center gap-1">Website</a>' if b.get('website') else ''
        cards += f"""
        <article class="bg-gray-800 rounded-xl p-6 card-hover">
            <div class="flex items-start justify-between mb-4">
                <h3 class="text-lg font-medium text-white hover:text-indigo-400 transition-colors">{b['business_name']}</h3>
                <span class="text-sm text-gray-400 capitalize">{b['business_category']}</span>
            </div>
            <p class="text-gray-400 text-sm mb-3 line-clamp-2">{b['address']}</p>
            <div class="flex items-center gap-2 mb-4">
                <div class="text-yellow-500 text-sm">⭐ {b['rating']}</div>
                <div class="text-gray-400 text-xs">({b['reviews_count']} reviews)</div>
            </div>
            <div class="flex flex-col sm:flex-row gap-3 mb-4">
                <a href="tel:{b['phone']}" class="text-indigo-400 hover:text-indigo-300 text-sm transition-colors">{b['phone']}</a>
                {web_link}
            </div>
            <div class="text-xs text-gray-500 mb-3">
                <a href="{b['google_maps_url']}" target="_blank" class="text-indigo-400 hover:text-indigo-300 transition-colors">View on Map</a>
            </div>
            <span class="text-green-500 text-xs capitalize">{b['business_status']}</span>
        </article>
        """
    
    start_marker = "{% for b in businesses %}"
    end_marker = "{% endfor %}"
    start_idx = html.find(start_marker)
    end_idx = html.find(end_marker) + len(end_marker)
    if start_idx != -1 and end_idx != -1:
        html = html[:start_idx] + cards + html[end_idx:]
        
    return HTMLResponse(content=html)

@app.get("/api/businesses")
async def api_businesses(category: str = None, search: str = None):
    businesses = load_businesses()
    filtered = businesses
    if category and category != "All":
        filtered = [b for b in filtered if b["business_category"] == category]
    if search:
        s = search.lower()
        filtered = [b for b in filtered if s in b["business_name"].lower() or s in b["address"].lower() or s in b["business_category"].lower()]
    return JSONResponse(filtered)

@app.get("/api/stats")
async def api_stats():
    businesses = load_businesses()
    total = len(businesses)
    cat_counts = {}
    for b in businesses:
        cat_counts[b["business_category"]] = cat_counts.get(b["business_category"], 0) + 1
    return JSONResponse({
        "total": total,
        "categories": cat_counts,
        "avg_rating": round(sum(b["rating"] for b in businesses) / len(businesses), 2) if businesses else 0,
        "total_reviews": sum(b["reviews_count"] for b in businesses)
    })
