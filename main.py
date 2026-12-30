import json

with open('wrrap-yt/YouTube and YouTube Music/history/watch-history.json', 'r') as history:
    data = json.load(history) # TODO: Get the data from the website instead of the local file
    videos_watched = 0
    advertisement = 0
    all_type = 0
    most_active_day = None
    for item in data:

        if 'title' in item: 
            all_type += 1
            if item.get('details') and any(detail.get('name') == 'From Google Ads' for detail in item['details']):
                advertisement += 1
            else:
                videos_watched += 1

      # the most acctive day of the year
      most_active_day = max(set(item.get('date', '') for item in data if 'title' in item))
    print(f"Total videos watched: {videos_watched}")
    print(f"Total ads watched: {advertisement}")
    print(f"Total items: {all_type}")
    print(f"Most active day: {most_active_day}")