# SmartFit: Intelligent Dressing Recommendation System
# Author: Zihan Gu
# Date: 2025-11-2
# Description:
# A richer version of SmartFit that intelligently recommends outfits
# based on gender, weather, occasion, and mood.

import random


# 1. Load clothing database

def load_clothes_database(filename):
    """Read clothing database from file and return a list of records."""
    clothes_list = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                if line.startswith("#") or not line.strip():
                    continue
                parts = line.strip().split(",")
                if len(parts) == 5:
                    clothes_list.append({
                        "gender": parts[0],
                        "weather": parts[1],
                        "occasion": parts[2],
                        "mood": parts[3],
                        "recommendation": parts[4]
                    })
    except FileNotFoundError:
        print(" Error: clothes.txt not found. Please check the path.")
    return clothes_list



# 2. Get and validate user input

def get_user_input():
    """Collect and validate user input."""
    print("\n Welcome to SmartFit – Your Intelligent Fashion Assistant!")

    valid_genders = ["male", "female"]
    valid_weather = ["sunny", "rainy", "cold", "cloudy"]
    valid_occasion = ["casual", "formal", "date", "party"]
    valid_mood = ["happy", "calm", "confident", "relaxed", "energetic"]

    # helper function for validation
    def validate(prompt, valid_list):
        while True:
            value = input(prompt).strip().lower()
            if value in valid_list:
                return value
            print(f" Invalid input. Please choose from: {', '.join(valid_list)}")

    gender = validate("Enter your gender (male/female): ", valid_genders)
    weather = validate("Enter today's weather (sunny/rainy/cold/cloudy): ", valid_weather)
    occasion = validate("Enter the occasion (casual/formal/date/party): ", valid_occasion)
    mood = validate("Enter your mood (happy/calm/confident/relaxed/energetic): ", valid_mood)

    return gender, weather, occasion, mood



# 3. Intelligent matching logic

def find_best_match(database, gender, weather, occasion, mood):
    """
    Intelligent recommendation:
    - Full match (4/4)
    - Partial match (3/4 or 2/4)
    - Random pick if multiple matches exist
    """
    if not database:
        return "No database loaded."

    def score(item):
        s = 0
        s += (item["gender"] == gender)
        s += (item["weather"] == weather)
        s += (item["occasion"] == occasion)
        s += (item["mood"] == mood)
        return s

    scored = [(score(it), it["recommendation"]) for it in database]
    best_score = max(scored, key=lambda x: x[0])[0] if scored else 0

    if best_score == 0:
        return "No close match found. Try classic jeans and a white shirt!"

    candidates = [rec for sc, rec in scored if sc == best_score]
    return random.choice(candidates)



# 4. Record history

def save_history(filename, gender, weather, occasion, mood, recommendation):
    """Save user query to history.txt."""
    try:
        with open(filename, "a", encoding="utf-8") as file:
            file.write(f"{gender},{weather},{occasion},{mood},{recommendation}\n")
    except Exception as e:
        print(f" Unable to save history: {e}")



# 5. Main program loop

def main():
    clothes_data = load_clothes_database("clothes.txt")

    while True:
        gender, weather, occasion, mood = get_user_input()
        recommendation = find_best_match(clothes_data, gender, weather, occasion, mood)

        print("\n Your SmartFit Recommendation:")
        print("──────────────────────────────────────")
        print(f" Weather: {weather.capitalize()}")
        print(f" Occasion: {occasion.capitalize()}")
        print(f" Mood: {mood.capitalize()}")
        print(f" Outfit Suggestion: {recommendation}")
        print("──────────────────────────────────────\n")

        save_history("history.txt", gender, weather, occasion, mood, recommendation)

        again = input("Would you like another recommendation? (yes/no): ").strip().lower()
        if again != "yes":
            print("\n Thank you for using SmartFit! Stay stylish and confident!")
            break



# Entry point
if __name__ == "__main__":
    main()

