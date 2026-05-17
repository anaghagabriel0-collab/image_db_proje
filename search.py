from utils import normalize_tag
def search_images(image_db, query):
    #Get user input
    
    words = query.lower().split()


    
    #now do the actual search
    results = []
    #search_tokens = set(search_string.split)
    for image, data in image_db.items():
        tags = [normalize_tag(t.lower()) for t in data["tags"]]
        score = 0 
        
        for word in words:
            for tag in tags:    
                if word == tag:
                    #EXACT MATCH!")
                    score += 3

                elif word in tag:
                    #PARTIAL MATCH!")
                    score +=1
        """slighly penalty for too many tags"""
        score -= len(tags) * 0.1

        if score > 0:
            results.append((image, score))
    
    results.sort(key=lambda x: x[1], reverse=True)

    print("Results:")
    for image, score in results:
        print(f"- {image} (score: {score})")
    if not results:
        print("No matches found.")


