from scanner import scan_images, IMAGE_FOLDER
from suggestions import suggest_tags
from database import load_db
from search import search_images
from tagging import manage_tags
from utils import get_tag_frequency

print("\n ******A program that allows users to tag images for easy retrieval******")
def main():
    loaded_db = load_db()

    #load database

    if loaded_db:
        image_db = loaded_db
        print("Database loaded.")
    else:
        image_db = {}
        
    #Always scan for new images
    new_images = scan_images(IMAGE_FOLDER)

    for image_name, data in new_images.items():
        if image_name not in image_db:
            image_db[image_name] = data
    print("Image database updated")   

    
    while True:
        print("\n1. Show Images")
        print("2. Manage Tags")
        print("3. Search")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            print("Image found: ")
            for name in image_db:
                print("-", name)
        
        elif choice == "2":
            manage_tags(image_db)
        elif choice == "3":
            query=input("search:")
            outcome = search_images(image_db, query)
            results = outcome
            if results and results[0][1] >= 2:
                print(results)
            else:
                suggestions = suggest_tags(image_db, query)
                frequent_tags = get_tag_frequency(image_db)
                if suggestions:
                    print("Did you mean:")
                    suggestions.sort(key=lambda tag: frequent_tags.get(tag, 0), reverse=True)
                    for s in suggestions:
                        print("-", s)

        elif choice == "4":
            break
        else:
            print("Invalid choice")
    
if __name__== "__main__":
    main()
    


      