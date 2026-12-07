import requests

BASE = "http://127.0.0.1:8000"
batches = [
    {"record_id":"valid_demo_1","open_orders":120,"items_per_order":4,"robot_availability":80,
     "picker_availability":90,"packing_queue":20,"minutes_to_cutoff":100,
     "aisle_congestion":25,"priority_batch":0},
    {"record_id":"valid_demo_2","open_orders":420,"items_per_order":8,"robot_availability":55,
     "picker_availability":70,"packing_queue":140,"minutes_to_cutoff":35,
     "aisle_congestion":85,"priority_batch":1}
]
for item in batches:
    r = requests.post(f"{BASE}/predict", json=item, timeout=10)
    print("VALID", r.status_code, r.json())

invalid = batches[0].copy()
invalid["record_id"] = "invalid_demo"
invalid["robot_availability"] = 120
r = requests.post(f"{BASE}/predict", json=invalid, timeout=10)
print("INVALID", r.status_code, r.json())

