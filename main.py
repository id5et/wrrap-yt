import json

with open('/Users/maxbruch/sendbox/wrrap-yt/YouTube and YouTube Music/history/watch-history.json', 'r') as history:
    data = json.load(history)

    for item in data:
        if 'title' in item:
            print(item['title'])
            
        else:
            print("No title found for this item.")
    