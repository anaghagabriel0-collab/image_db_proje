import json
from scanner import BASE_DIR
def save_db(image_db, filename="image_db.json"):
    filepath = BASE_DIR / filename
    with open(filepath, "w") as file:
        json.dump(image_db, file, indent=4)
        

def load_db(filename="image_db.json"):
    filepath = BASE_DIR / filename
    if filepath.exists():
        with open(filepath, "r") as file:
            return json.load(file)
    return None