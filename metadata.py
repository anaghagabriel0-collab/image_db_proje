from PIL import Image
from PIL.ExifTags import TAGS

def extract_meta_data(image_path):
    metadata = {
        "year": "Unknown",
        "date": "Unknown",
        "location": "Unknown"
    }

    try:
        image = Image.open(image_path)
        exif_data = image._getexif()

        if exif_data:
            for tag_id, value in exif_data.items():
                tag = TAGS.get(tag_id, tag_id)
                
                if tag == "DateTimeOriginal":
                    date = value.split("")[0].replace(":", "-")
                    metadata["date"] = date
                    metadata["year"] = date.split("-")[0]
    except Exception:
        pass
    return metadata