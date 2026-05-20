def normalize_tag(tag):
    return tag.lower().strip()

def get_tag_frequency(image_db):
    frequencies = {}

    for data in image_db.values():
        for tag in data["tags"]:
            tag = normalize_tag(tag)

            if tag in frequencies:
                frequencies["tag"] += 1
            else:
                frequencies["tag"] = 1
    return frequencies