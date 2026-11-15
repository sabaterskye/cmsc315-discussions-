"""
=====================================================
UNIT 5 DISCUSSION: SEARCH ALGORITHMS (LINEAR vs BINARY)
=====================================================

INSTRUCTIONS:
In this assignment, you will implement and analyze two
fundamental search algorithms: linear search and binary search.

You will demonstrate your understanding by modifying the
provided code, running experiments on different dataset sizes,
and clearly explaining your results through code comments
and program output.
"""



def linear_search(lst, target, comparisons=None):
    """
    Search through the list from beginning to end.

    Linear search has O(n) time complexity because
    it may need to check every item in the list.
    The larger the list, the more comparisons needed.
    """

    count = 0

    for index in range(len(lst)):
        count += 1

        if lst[index] == target:
            if comparisons is not None:
                comparisons.append(count)
            return index

    if comparisons is not None:
        comparisons.append(count)

    return -1


def binary_search(lst, target, comparisons=None):
    """
    Search a sorted list by repeatedly dividing
    the search area in half.

    Each iteration eliminates approximately half
    of the remaining possibilities. This gives
    binary search O(log n) time complexity.
    """

    left = 0
    right = len(lst) - 1
    count = 0

    while left <= right:
        middle = (left + right) // 2
        count += 1

        if lst[middle] == target:
            if comparisons is not None:
                comparisons.append(count)
            return middle

        elif lst[middle] < target:
            # Target is larger, so search the right half.
            left = middle + 1

        else:
            # Target is smaller, so search the left half.
            right = middle - 1

    if comparisons is not None:
        comparisons.append(count)

    return -1


def test_searches(lst, target):
    """Run both algorithms and display their results."""

    linear_count = []
    binary_count = []

    linear_result = linear_search(lst, target, linear_count)
    binary_result = binary_search(lst, target, binary_count)

    print(f"Searching for flight number: {target}")
    print(f"Linear Search: Index {linear_result}")
    print(f"Binary Search: Index {binary_result}")
    print(f"Linear Comparisons: {linear_count[0]}")
    print(f"Binary Comparisons: {binary_count[0]}")

    if linear_result == binary_result:
        print("Both algorithms produced the same result.")
    else:
        print("The algorithms produced different results.")

    print()


def main():

    print("=== UNIT 5: SEARCH ALGORITHMS ===")

    # ==========================================
    # SMALL DATASET
    # ==========================================

    print("\n=== SMALL DATASET TEST ===")

    # A small sorted list of fictional airline flight numbers.
    small_flights = [101, 205, 310, 415, 520,
                     625, 730, 835, 940, 1045]

    print("Flight Schedule:", small_flights)

    # Test a flight number that exists.
    test_searches(small_flights, 520)

    # Test a flight number that does not exist.
    test_searches(small_flights, 999)

    # Both algorithms find the same results.
    # However, binary search can eliminate half the
    # remaining search area during each iteration.


    # ==========================================
    # LARGE DATASET
    # ==========================================

    print("\n=== LARGE DATASET TEST ===")

    # Create a larger sorted flight schedule containing
    # 19,000 fictional flight numbers.
    large_flights = list(range(1000, 20000))

    print("Total Flights in Schedule:", len(large_flights))

    # Search for a flight near the end of the schedule.
    test_searches(large_flights, 17842)

    # Search for a flight number that is not scheduled.
    test_searches(large_flights, 25000)

    # Linear search must check many individual flight numbers.
    # Binary search repeatedly eliminates half the list.
    # This makes binary search much more efficient as
    # the size of the flight schedule increases.


    # ==========================================
    # EDGE CASES
    # ==========================================

    print("\n=== EDGE CASE TESTS ===")

    # Edge Case 1: Empty flight schedule.
    empty_schedule = []

    print("\nEdge Case 1: Empty Schedule")
    print("Linear Search:", linear_search(empty_schedule, 101))
    print("Binary Search:", binary_search(empty_schedule, 101))

    # Both algorithms return -1 because there are
    # no flight numbers available to search.

    # Edge Case 2: Single flight in the schedule.
    single_flight = [520]

    print("\nEdge Case 2: Single Flight")
    print("Searching for 520")
    print("Linear Search:", linear_search(single_flight, 520))
    print("Binary Search:", binary_search(single_flight, 520))

    # Both algorithms return index 0 because the
    # requested flight is the only item in the list.

    # Edge Case 3: Searching for the first and last values.
    print("\nEdge Case 3: First and Last Flight")

    print("First Flight (101):",
          linear_search(small_flights, 101))

    print("Last Flight (1045):",
          binary_search(small_flights, 1045))

    # Linear search finds the first item immediately.
    # Binary search can find the last item without
    # checking every flight number.


    # ==========================================
    # REAL-WORLD AVIATION SCENARIO
    # ==========================================

    print("\n=== REAL-WORLD AVIATION SCENARIO ===")

    # Imagine an airline employee checking whether
    # a flight is listed on the airport departure schedule.
    airport_schedule = [
        1105, 1120, 1145, 1200, 1215,
        1230, 1245, 1300, 1315, 1330
    ]

    requested_flight = 1245

    print("Airport Departure Schedule:", airport_schedule)
    print("Looking for Flight:", requested_flight)

    flight_index = binary_search(
        airport_schedule, requested_flight
    )

    if flight_index != -1:
        print("Flight Found!")
        print("Flight Position:", flight_index)
        print("Flight Number:", airport_schedule[flight_index])
    else:
        print("Flight Not Found in Departure Schedule.")

    # Binary search is useful here because the departure
    # schedule is already sorted. An employee can quickly
    # locate a flight without checking every entry.


    # ==========================================
    # PERFORMANCE ANALYSIS
    # ==========================================

    print("\n=== PERFORMANCE ANALYSIS ===")

    print("Linear Search: O(n)")
    print("Binary Search: O(log n)")
    print("Binary search is generally more efficient for")
    print("large, sorted datasets because it reduces the")
    print("search area by half with each iteration.")

    print("\n=== END OF PROGRAM ===")


if __name__ == "__main__":
    main()
