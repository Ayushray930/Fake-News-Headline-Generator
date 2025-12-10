import random

# Lists
subjects = [
    "Modi ji",
    "Yogi ji",
    "Rohit Sharma",
    "Virat kohli",
    "Ranveer singh",
    "Tiger shroff",
    "Mumbai metro"
]

actions = [
    "launches",
    "eats",
    "cancels",
    "dances with",
    "decides for a war"
    
]

places = [
    "Red Fort",
    "Taj Mahal",
    "Goa",
    "the garden",
    "the cricket ground"
]

# Loop
while True:
    sub = random.choice(subjects)
    act = random.choice(actions)
    plc = random.choice(places)

    headline = f"Breaking News: {sub} {act} at {plc}!"
    print("\n" + headline)

    user_input = input("Do you want to show another headline? (yes or no): ").strip().lower()
    if user_input == "no" :
        break

print("Thank you for using the Fake News Headline project.")

    
