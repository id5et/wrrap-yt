import json

with open('wrrap-yt/YouTube and YouTube Music/history/watch-history.json', 'r') as history:
    data = json.load(history) # TODO: Get the data from the website instead of the local file
    videos_watched = 0
    advertisement = 0
    for item in data:

        if 'title' in item: # TODO: Write a filter for ads and other non-video items
            if item.get('details') and any(detail.get('name') == 'From Google Ads' for detail in item['details']):
                advertisement += 1
            else:
                videos_watched += 1

    print(f"Total videos watched: {videos_watched}")
    print(f"Total ads watched: {advertisement}")