"""
Multi-Agent Orchestrator for 1,000 Jaipur Bangles Project
"""
import json
import os

output_dir = "C:/Users/pc/Agency/Google_Maps_Intelligence_Agent/output"
json_path = os.path.join(output_dir, "jaipur_1000_bangles_whatsapp.json")

with open(json_path, "r", encoding="utf-8") as f:
    records = json.load(f)

print(f"Loaded {len(records)} Jaipur Bangle records successfully.")

# Sharding for agents (6 teams)
shard_size = len(records) // 6
shards = {
    "gani_pipeline": records[0:shard_size],
    "tech_backend": records[shard_size:shard_size*2],
    "factory_qa": records[shard_size*2:shard_size*3],
    "architect_ui": records[shard_size*3:shard_size*4],
    "marco_strategy": records[shard_size*4:shard_size*5],
    "tajir_social": records[shard_size*5:]
}

shard_dir = "C:/Users/pc/Agency/Google_Maps_Intelligence_Agent/shards"
os.makedirs(shard_dir, exist_ok=True)

for agent_name, data in shards.items():
    sp_path = os.path.join(shard_dir, f"{agent_name}_shard.json")
    with open(sp_path, "w", encoding="utf-8") as sf:
        json.dump(data, sf, indent=2)
    print(f"Assigned {len(data)} records to {agent_name} -> {sp_path}")
