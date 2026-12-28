import json

with open('wrrap-yt/YouTube and YouTube Music/history/watch-history.json', 'r') as history:
    data = json.load(history) # TODO: Get the data from the website instead of the local file
    videos_watched = 0
    for item in data:
        print(item)
        videos_watched += 1

    if 'title' in item: # TODO: Write a filter for ads and other non-video items
        print(item['title'] + "\n")
    else:
        print("No title found for this item.")

    print(f"Total videos watched: {videos_watched}")