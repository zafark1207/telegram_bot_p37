import json
with open('regions.json', 'r', encoding='utf-8-sig') as f:
    text = json.load(f)

    for i in text:
        print(i['name'])