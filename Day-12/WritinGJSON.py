import json

config = {

    "browser" : "chrome",
    "url": "https://www.google.com",
    "timeout" : 10
}

with open("employees.json", "w") as json_file:

    json.dump(config, json_file, indent=4)