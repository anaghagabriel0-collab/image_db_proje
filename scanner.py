from metadata import extract_meta_data
from pathlib import Path 
BASE_DIR = Path(__file__).parent
IMAGE_FOLDER = BASE_DIR / "images"
SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png"}
def scan_images(folder):
    image_db = {}
    #Iterate through the files and fetch images
    for file in folder.iterdir():
        if file.suffix.lower() in SUPPORTED_EXTENSIONS:
            image_db[file.name] = {
                "path": str(file),
                "tags": [],
                "metadata": extract_meta_data(file)
            }
    return image_db