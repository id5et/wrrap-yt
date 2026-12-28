import json

with open('/Users/maxbruch/sendbox/wrrap-yt/YouTube and YouTube Music/history/watch-history.json', 'r') as f:
    data = json.load(f)
    print(type(data))

    