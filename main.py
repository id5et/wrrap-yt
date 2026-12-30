import json
import time
from collections import Counter

with open('wrrap-yt/YouTube and YouTube Music/history/watch-history.json', 'r') as history:
    data = json.load(history) # TODO: Get the data from the website instead of the local file
    videos_watched = 0
    advertisement = 0
    all_type = 0
    #most_active_day = None
    #most_active_day = Counter([time.strftime('%Y-%m-%d', time.strptime(item['time'], '%Y-%m-%dT%H:%M.%fZ')) for item in data]).most_common(1)[0][0]
    
    for item in data:
        if 'title' in item: 
            if item.get('details') and any(detail.get('name') == 'From Google Ads' for detail in item['details']):
                advertisement += 1
            else:
                videos_watched += 1
         # the most active day of the yearʼ
      #  most_active_day = Counter([time.strftime('%Y-%m-%d', time.strptime(item['time'][:10], '%Y-%m-%dT%H:%M.%fZ')) for item in data]).most_common(1)[0][0]
        most_active_day = Counter([ item['time'][:10] for item in data]).most_common(1)[0][0]
        if 'title' in item and item['title'] != 'Viewed Ads On YouTube Homepage':
            most_watched_channel = Counter([item['title'] for item in data if 'title' in item]).most_common(1)[0][0]

    print(f"Total videos watched: {videos_watched}")
    print(f"Total ads watched: {advertisement}")
    #print(f"Total items: {all_type}")
    print(f"Most active day: {most_active_day}")
    print(f"Most watched channel: {most_watched_channel}")