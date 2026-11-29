
import re
import random

destinations = {
    "beaches": ["Maldives", "Bali", "Hawaii", "Phuket", "Goa"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas", "Manali"],
    "cities": ["Paris", "Tokyo", "New York", "London", "Dubai"]
}

jokes = [
    "Why don't scientists trust atoms? Because they make up everything!",
    "What do you call a fake noodle? An impasta!",
    "Why did the scarecrow win an award? Outstanding in his field!",
    "Why did the bicycle fall over? Because it was two-tired!",
    "Why don't skeletons fight? They don't have the guts!"
]

def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

def recommend():
    print("TravelBot: Beaches, mountains or cities?")
    preference = normalize_input(input("You: "))

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(f"TravelBot: How about {suggestion}?")
        answer = normalize_input(input("Do you like it? (yes/no): "))

        if answer == "yes":
            print(f"TravelBot: Enjoy {suggestion}!")
        else:
            print("TravelBot: Let's try another destination.")
    else:
        print("TravelBot: Sorry, I don't have that destination type.")

def packing_tips():
    location = input("Where to? ")
    days = input("How many days? ")
    print(f"Packing tips for {days} days in {location}:")
    print("- Pack appropriate clothing.")
    print("- Bring a reusable water bottle.")
    print("- Carry travel documents and medicines.")
    print("- Pack chargers and extra cash.")

def tell_joke():
    print("TravelBot:", random.choice(jokes))

def travel_budget():
    try:
        days = int(input("How many days? "))
        budget = float(input("Daily budget? "))
        if days > 0 and budget > 0:
            print("TravelBot: Total budget:", days * budget)
        else:
            print("TravelBot: Enter positive values.")
    except ValueError:
        print("TravelBot: Enter valid numbers.")

def activities():
    options = {
        "beaches": ["Swimming", "Surfing", "Scuba Diving"],
        "mountains": ["Hiking", "Camping", "Photography"],
        "cities": ["Shopping", "Sightseeing", "Food Tours"]
    }
    choice = normalize_input(input("Beaches, mountains or cities? "))
    if choice in options:
        print("TravelBot: Activities:", ", ".join(options[choice]))
    else:
        print("TravelBot: Invalid destination type.")

def hotel():
    print("TravelBot: Hotel suggestions:")
    print("- Luxury Hotel")
    print("- Budget Hotel")
    print("- Beach Resort")
    print("- Mountain Resort")

def checklist():
    items = ["Passport", "Clothes", "Charger", "Medicines",
             "Toothbrush", "Sunglasses"]
    print("TravelBot: Packing Checklist:")
    for item in items:
        print("-", item)

def show_help():
    print("\nI can:")
    print("- Recommend travel destinations.")
    print("- Provide packing tips.")
    print("- Tell you a joke.")
    print("- Calculate travel budget.")
    print("- Suggest travel activities.")
    print("- Recommend hotels.")
    print("- Show packing checklist.")
    print("Type 'exit' or 'quit' to stop.")

def chat():
    print("TravelBot: Hello! I'm your travel assistant.")
    name = input("What's your name? ")
    show_help()

    while True:
        user_input = normalize_input(input(f"{name}: "))

        if "recommend" in user_input or "suggest" in user_input:
            recommend()
        elif "packing" in user_input:
            packing_tips()
        elif "budget" in user_input:
            travel_budget()
        elif "activities" in user_input:
            activities()
        elif "hotel" in user_input:
            hotel()
        elif "checklist" in user_input:
            checklist()
        elif "joke" in user_input or "funny" in user_input:
            tell_joke()
        elif "help" in user_input:
            show_help()
        elif user_input in ["exit", "quit"]:
            print(f"TravelBot: Goodbye, {name}! Safe travels!")
            break
        else:
            print("TravelBot: Could you rephrase?")

if __name__ == "__main__":
    chat()
