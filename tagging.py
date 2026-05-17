from database import save_db
from utils import normalize_tag
def add_tags(image_db):
    image_name = input("Enter image filename: ").strip()
    #Check if the inputted data is in database
    if image_name not in image_db:
        print("Image not found.")
        return
    tags = input("Enter tags (space separated): ").lower().split()
    for tag in tags:
        normalize_tag(tag)

    image_db[image_name]["tags"].extend(tags)
    image_db[image_name]["tags"] = list(set(image_db[image_name]["tags"]))
    save_db(image_db)
    print("Tags automatically saved.")