import requests,json

url = "https://v2.jokeapi.dev/joke/Programming?safe-mode"
response_json = requests.get(url).json() # Haal JSON uit response.
with open("joke_api.json","w") as file:
    json.dump(response_json,file)
# Bepaal of de grap uit 1 of 2 delen bestaat.
for joke in response_json["joke"]:

    if ("joke" in response_json):
        print(response_json["joke"])     # De grap
else:
    print(response_json["setup"])    # De setup
    print(response_json["delivery"]) # De punchline