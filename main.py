import json

with open('wrrap-yt/YouTube and YouTube Music/history/watch-history.json', 'r') as history:
    data = json.load(history) # TODO: Get the data from the website instead of the local file

    for item in data:
        if 'title' in item:
            print(f"Title: {item['title']}")
            
        else:
            print("No title found for this item.")
    