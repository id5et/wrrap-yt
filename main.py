import json

with open('wrrap-yt/YouTube and YouTube Music/history/watch-history.json', 'r') as history:
    data = json.load(history) # TODO: Get the data from the website instead of the local file

    withSubtitles = 0
    withoutSubtitles = 0
    for item in data:
        print(item)
        if item.get("subtitles") is not None:
            withSubtitles += 1
        else:
            withoutSubtitles += 1

    if 'title' in item:
        print(item['title'])
    else:
        print("No title found for this item.")

    print(f"Total videos watched: {withSubtitles}")
    print(f"Total ad watched: {withoutSubtitles}")
    