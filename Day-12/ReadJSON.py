import json

with open("employees.json", "r") as json_file:

    data = json.load(json_file)

    print(data["browser"])
    print(data["url"])
    print(data["timeout"])