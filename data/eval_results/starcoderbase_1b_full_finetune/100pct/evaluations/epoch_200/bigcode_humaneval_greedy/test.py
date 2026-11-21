import json

with open("generations_humaneval.json", "r") as f:
    content = json.load(f)
    for i in content:
        print(i)
        print("\n\n")

    print(len(content))
    