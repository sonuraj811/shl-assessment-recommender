import json
import os

CATALOGUE_PATH = os.path.join(os.path.dirname(__file__), 'catalogue.json')

def load_catalogue():
    if not os.path.exists(CATALOGUE_PATH):
        return []
    with open(CATALOGUE_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)

CATALOGUE = load_catalogue()

def get_test_type(keys):

    if not keys:
        return "O" 
    for key in keys:
        if "Knowledge & Skills" in key:
            return "K"
        elif "Personality" in key or "Behavior" in key:
            return "P"
        elif "Competencies" in key:
            return "C"
        elif "Simulations" in key:
            return "S"
        elif "Ability" in key or "Aptitude" in key:
            return "A"
    return keys[0][0].upper()

def get_catalogue_summary():
    summary = []
    for item in CATALOGUE:
        t_type = get_test_type(item.get("keys", []))
        summary.append({
            "id": item["entity_id"],
            "name": item["name"],
            "description": item.get("description", ""),
            "url": item.get("link", ""),
            "job_levels": item.get("job_levels", []),
            "test_type": t_type
        })
    return summary
