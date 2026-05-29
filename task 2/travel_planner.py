
destinations = {
    "Hyderabad": {
        "places": ["Charminar", "Golconda Fort", "Ramoji Film City"],
        "food": ["Hyderabadi Biryani", "Haleem", "Double Ka Meetha"],
        "hotel_cost": 2500
    },
    "Goa": {
        "places": ["Baga Beach", "Calangute Beach", "Fort Aguada"],
        "food": ["Fish Curry", "Prawn Balchao", "Bebinca"],
        "hotel_cost": 4000
    },
    "Delhi": {
        "places": ["Red Fort", "India Gate", "Qutub Minar"],
        "food": ["Chole Bhature", "Butter Chicken", "Paratha"],
        "hotel_cost": 3000
    }
}

print("AI TRAVEL PLANNER")
print()

destination = input("Enter destination (Hyderabad/Goa/Delhi): ")
days = int(input("Number of days: "))
budget = int(input("Enter budget: "))

if destination in destinations:

    data = destinations[destination]

    total_cost = data["hotel_cost"] * days

    print("\n TRAVEL PLAN-->")
    print("Destination:", destination)

    print("\nRecommended Tourist Places:")
    for place in data["places"]:
        print("-", place)

    print("\nRecommended Food:")
    for food in data["food"]:
        print("-", food)

    print("\nEstimated Hotel Cost:", total_cost)

    if budget >= total_cost:
        print("Budget Status: Budget is sufficient.")
    else:
        print("Budget Status: Budget may not be sufficient.")

else:
    print("Destination not available in knowledge base.")