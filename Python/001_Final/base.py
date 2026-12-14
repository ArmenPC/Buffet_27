# Type "pip install sklearn" into the terminal
import json
import random
import joblib
from datetime import datetime
import requests

model = joblib.load("./intents.pkl")

with open("./intents.json") as file:
    data = json.load(file)["intents"]

def get_response(tag):
    for intent in data:
        if intent["tag"] == tag:
            found_intent = intent
            break
    response = random.choice(found_intent["responses"])
    return response

print("Welcome to Chatbot")
last_tag = None

while True:
    user_input = input("You: ")
    user_input = user_input.lower()
    if user_input == "exit":
        print("Cya")
        break

    predicted_tag = model.predict([user_input])[0]
    if predicted_tag == "more":
        predicted_tag = last_tag

    output_response = get_response(predicted_tag)
    last_tag = predicted_tag

    print("Chatbot: " + output_response)