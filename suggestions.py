from utils import normalize_tag
def get_all_tags(image_db):
    tags = set()

    for data in image_db.values():
        tags.update(data["tags"])
    
    return tags

def suggest_tags(image_db, query):
    query = query.lower().strip()
    all_tags = get_all_tags(image_db)
    
    return [normalize_tag(tag) for tag in all_tags if tag.startswith(query)]