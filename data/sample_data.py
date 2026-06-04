# Sample locations (nodes)

locations = [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F"
]

# Road network (edges)
# Format: (source, destination, distance)

roads = [
    ("A", "B", 4),
    ("A", "C", 2),
    ("B", "D", 5),
    ("C", "D", 8),
    ("C", "E", 10),
    ("D", "E", 2),
    ("D", "F", 6),
    ("E", "F", 3)
]


def display_data():
    print("=" * 40)
    print("INTELLIGENT ROUTE PLANNER DATASET")
    print("=" * 40)

    print("\nLocations:")
    for location in locations:
        print(location)

    print("\nRoad Connections (Distance in km):")
    for source, destination, distance in roads:
        print(f"{source} <--> {destination} : {distance} km")

    print("\nTotal Locations:", len(locations))
    print("Total Roads:", len(roads))