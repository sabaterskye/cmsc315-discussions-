
def main():
    print("=== UNIT 6: DICTIONARIES AS HASH TABLES ===")

    # ===============================
    # CREATE A HASH TABLE
    # ===============================K

    # This dictionary stores plants and their information.
    # Python dictionaries use hashing to locate values by their keys.
    plants = {}

    # Add five plants and their details.
    plants["Oak Tree"] = "Produces acorns"
    plants["Sunflower"] = "Attracts pollinators"
    plants["Lavender"] = "Attracts bees"
    plants["Fern"] = "Grows in shaded areas"
    plants["Milkweed"] = "Supports monarch butterflies"

    print("\n=== INSERT OPERATIONS ===")
    print("Current plant dictionary:")
    print(plants)

    # ===============================
    # LOOKUP OPERATIONS
    # ===============================

    print("\n=== LOOKUP OPERATIONS ===")

    # Use keys to quickly retrieve specific plant information.
    print("Oak Tree:", plants["Oak Tree"])
    print("Milkweed:", plants["Milkweed"])

    # ===============================
    # UPDATE OPERATIONS
    # ===============================

    print("\n=== UPDATE OPERATIONS ===")
    print("Before update:", plants)

    # Assigning a new value to an existing key replaces its old value.
    plants["Sunflower"] = "Provides seeds for birds"

    print("After update:", plants)

    # ===============================
    # DELETE OPERATIONS
    # ===============================

    print("\n=== DELETE OPERATIONS ===")
    print("Before deletion:", plants)

    # The pop() method removes the selected key and its value.
    plants.pop("Fern")

    print("After deletion:", plants)

    # ===============================
    # EDGE CASES
    # ===============================

    print("\n=== EDGE CASES ===")

    # get() safely handles a key that does not exist.
    print("Missing plant:", plants.get("Rose", "Plant not found"))

    # pop() can safely remove a missing key with a default value.
    removed = plants.pop("Cactus", "Plant not found")
    print("Delete missing plant:", removed)

    # Updating a missing key creates a new key-value pair.
    plants["Wildflower"] = "Provides food for pollinators"
    print("After adding missing key:", plants)

    # An empty dictionary contains no key-value pairs.
    empty_plants = {}
    print("Empty dictionary:", empty_plants)


    # ===============================
    # REAL-WORLD SCENARIO
    # ===============================

    print("\n=== NATURE CONSERVATION CENTER ===")

    # A conservation center tracks plants in its nature preserve.
    nature_center = {
        "Red Maple": "Native tree",
        "Black-Eyed Susan": "Native wildflower",
        "Monarch Butterfly": "Pollinator",
        "White Oak": "Wildlife habitat"
    }

    print("Current nature center records:")
    for name, description in nature_center.items():
        print(name, "-", description)

    # Update a record when new information is collected.
    nature_center["Monarch Butterfly"] = "Pollinator and protected species"

    print("\nUpdated conservation record:")
    print("Monarch Butterfly:", nature_center["Monarch Butterfly"])

    # Remove a record when a species is no longer being tracked.
    nature_center.pop("White Oak")

    print("\nFinal nature center records:")
    print(nature_center)


if __name__ == "__main__":
    main()
