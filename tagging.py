from database import save_db
from utils import normalize_tag

"""def add_tags(image_db):
    
    
    
    """

def manage_tags(image_db):
    image_name = input("Enter image filename: ").strip()
    #Check if the inputted data is in database
    if image_name not in image_db:
        print("Image not found.")
        return
    choice = input("Choose any option;(add, edit, remove): ").lower()
    if choice == "add":
        tags = input("Enter tags (space separated): ").lower().split()
        for tag in tags:
            normalize_tag(tag)
        image_db[image_name]["tags"].extend(tags)
        image_db[image_name]["tags"] = list(set(image_db[image_name]["tags"]))
        save_db(image_db)
        print("Tags automatically saved.")

    elif choice == "edit":
        print(f"Tags in {image_name}:")
        for tag in image_db[image_name]["tags"]:
            print(tag)
        old_tag = input("enter tag to edit: ")
        new_tag = input("enter new tag: ")
        if old_tag in image_db[image_name]["tags"]:
            image_db[image_name]["tags"].remove(old_tag)
            image_db[image_name]['tags'].append(new_tag)
        print(f"{old_tag} updated to {new_tag}")
        save_db(image_db)
        print("done")
    elif choice == "remove":
        print(f"Tags in {image_name}:")
        for tag in image_db[image_name]["tags"]:
            print(tag)
        del_tag = input("Enter tag to delete: ")
        if del_tag in image_db[image_name]["tags"]:
            image_db[image_name]["tags"].remove(del_tag)
            save_db(image_db)
        else:
            print("Not found")
        
    else:
        print("Invalid choice")
