import json

with open('/YouTube and YouTube Music/history/watch-history.json', 'r') as history:
    data = json.load(history)

    for item in data:
        print(f"Title: {item['title']}")
        print(f"URL: {item['url']}")
        print(f"Date: {item['date']}")
        print("-" * 40)