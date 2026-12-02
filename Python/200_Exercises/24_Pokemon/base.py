import requests

who = input("What pokemon would you like? ")
pokemon = requests.get("https://pokeapi.co/api/v2/pokemon/"+who).json()

# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer

print(pokemon["name"])
print(pokemon["base_experience"])
print(pokemon["height"])
print(pokemon["is_default"])
print(pokemon["order"])
print(pokemon["weight"])
print(pokemon["abilities"][0]["ability"]["name"])