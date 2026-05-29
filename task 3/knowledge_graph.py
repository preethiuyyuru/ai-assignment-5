# Simple Knowledge Graph

knowledge_graph = {
    "Hyderabad": {
        "hasPlace": ["Charminar", "Golconda Fort"],
        "hasFood": ["Biryani", "Haleem"]
    },
    "Goa": {
        "hasPlace": ["Baga Beach", "Fort Aguada"],
        "hasFood": ["Fish Curry", "Bebinca"]
    }
}

print("KNOWLEDGE GRAPH DEMO")
print()

city = input("Enter city (Hyderabad/Goa): ")

if city in knowledge_graph:

    print("\nTourist Places:")
    for place in knowledge_graph[city]["hasPlace"]:
        print("-", place)

    print("\nFood Recommendations:")
    for food in knowledge_graph[city]["hasFood"]:
        print("-", food)

else:
    print("City not found in Knowledge Graph")