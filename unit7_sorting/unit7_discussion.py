
"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS
BUBBLE SORT VS MERGE SORT
Nature Theme: Organizing Nature Data
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

The goal is to demonstrate coding ability and understanding
of algorithm efficiency and behavior using nature-related data.
"""


def bubble_sort(lst):
    """
    Implement Bubble Sort.

    Create a copy so the original list stays unchanged.
    Compare neighboring values and swap them when needed.
    Repeat until the list is sorted.
    """
    sorted_lst = lst.copy()

    # Move larger values toward the end of the list.
    for i in range(len(sorted_lst)):
        swapped = False

        for j in range(len(sorted_lst) - 1 - i):
            if sorted_lst[j] > sorted_lst[j + 1]:
                sorted_lst[j], sorted_lst[j + 1] = sorted_lst[j + 1], sorted_lst[j]
                swapped = True

        # Stop early if no swaps were needed.
        if not swapped:
            break

    return sorted_lst


def merge_sort(lst):
    """
    Implement Merge Sort.

    Divide the list into smaller halves, sort each half,
    and combine them into one sorted list.
    """

    # A list with one or zero values is already sorted.
    if len(lst) <= 1:
        return lst.copy()

    # Divide the list into two halves.
    middle = len(lst) // 2
    left = merge_sort(lst[:middle])
    right = merge_sort(lst[middle:])

    # Combine the sorted halves.
    return merge(left, right)


def merge(left, right):
    """
    Compare values from both halves and build a sorted list.
    Add any remaining values after the comparisons.
    """
    result = []
    i = 0
    j = 0

    # Compare the smallest remaining values.
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add any values that were not compared.
    result.extend(left[i:])
    result.extend(right[j:])

    return result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")
    print("Nature Data Sorting Project")

    # ===============================
    # DATASET #1: TREE HEIGHTS
    # ===============================

    print("\n=== DATASET #1: TREE HEIGHTS ===")

    # Heights of different trees measured in feet.
    dataset1 = [45, 18, 72, 31, 56, 12, 63, 27]

    print("Original tree heights:", dataset1)

    bubble_result = bubble_sort(dataset1)
    merge_result = merge_sort(dataset1)

    print("Bubble Sort:", bubble_result)
    print("Merge Sort:", merge_result)
    print("Results match:", bubble_result == merge_result)

    # ===============================
    # DATASET #2: RAINFALL
    # ===============================

    print("\n=== DATASET #2: RAINFALL ===")

    # Weekly rainfall measurements in millimeters.
    dataset2 = [14, 32, 8, 45, 21, 5, 38, 17, 29]

    print("Original rainfall measurements:", dataset2)

    bubble_result = bubble_sort(dataset2)
    merge_result = merge_sort(dataset2)

    print("Bubble Sort:", bubble_result)
    print("Merge Sort:", merge_result)
    print("Results match:", bubble_result == merge_result)

    # ===============================
    # EDGE CASES
    # ===============================

    print("\n=== EDGE CASE TESTS ===")

    # An empty list has nothing to sort.
    empty_list = []
    print("\nEmpty list:", empty_list)
    print("Bubble Sort:", bubble_sort(empty_list))
    print("Merge Sort:", merge_sort(empty_list))

    # An already sorted list should stay the same.
    sorted_list = [5, 10, 15, 20, 25]
    print("\nAlready sorted:", sorted_list)
    print("Bubble Sort:", bubble_sort(sorted_list))
    print("Merge Sort:", merge_sort(sorted_list))

    # Duplicate values should still be sorted correctly.
    duplicate_list = [12, 5, 12, 3, 5, 18, 3]
    print("\nDuplicate values:", duplicate_list)
    print("Bubble Sort:", bubble_sort(duplicate_list))
    print("Merge Sort:", merge_sort(duplicate_list))

    # ===============================
    # REAL-WORLD NATURE EXAMPLE
    # ===============================

    print("\n=== REAL-WORLD EXAMPLE: WILDLIFE OBSERVATIONS ===")

    # Number of birds spotted during different observations.
    bird_counts = [23, 8, 41, 15, 32, 6, 19]

    print("Original bird counts:", bird_counts)
    print("Sorted bird counts:", merge_sort(bird_counts))

    print("The sorted data makes it easier to compare bird")
    print("sightings and identify the lowest and highest counts.")

    # ===============================
    # PERFORMANCE ANALYSIS
    # ===============================

    print("\n=== PERFORMANCE ANALYSIS ===")

    print("Bubble Sort: O(n^2) average and worst-case time.")
    print("Merge Sort: O(n log n) time complexity.")
    print("Bubble Sort works well with small or nearly sorted lists.")
    print("Merge Sort is more efficient for larger datasets.")
    print("Both algorithms produced the same sorted results.")


if __name__ == "__main__":
    main()
