from collections import Counter
import json

a = {}
with open('/Users/maxbruch/sendbox/wrrap-yt/YouTube and YouTube Music/history/watch-history.json', 'r') as f:
    data = json.load(f)
    print(type(data))

    
    
    
    
     withSubtitles = 0
    noSubtitles = 0
    Channels = []
    for item in data:
        if item.get("subtitles", None) : 
            withSubtitles += 1
            Channels.append(item['subtitles'][0]['name'])
            if 'title' in item:
                print(item['title'])

        else:
            noSubtitles += 1

print(f"Number of items with subtitles: {withSubtitles}")
print(f"Number of items without subtitles: {noSubtitles}")

print("Channels:")

for channel in Channels:
    amoutOfChannels = Channels.count(channel)

differentChannels = Counter(Channels)

print(f"Count: {amoutOfChannels}")
print(f"Different Channels: {differentChannels}")


top10 = differentChannels.most_common(10)
print("Top 10 Channels:")
for channel, count in top10:
    print(f"{channel}: {count}")