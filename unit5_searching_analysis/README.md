# Unit 5 Discussion: Search Algorithms

## Overview

This assignment compares linear search and binary search.

## Learning Objectives

- Implement linear search
- Implement binary search
- Compare performance
- Analyze algorithm efficiency

## Requirements

1. Test both algorithms on a small dataset.
2. Test both algorithms on a large dataset.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world search scenario.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain when to use linear versus binary search, including tradeoffs in real-world scenarios.

While completing this assignment, I learned how linear and binary search algorithms work and how their efficiency changes depending on the size of a dataset. I also got more practice using loops, conditional statements, lists, and functions in Python. One thing I found interesting was how binary search can eliminate half of the remaining search area with each iteration, making it much faster when working with larger datasets.

One challenge I encountered was understanding how to keep track of the search area in binary search and correctly update the left, right, and middle positions. I overcame this by breaking down each step and testing the algorithms with different datasets, including empty lists and lists with only one value. Comparing the number of comparisons also helped me understand the difference in performance.

In a real-world situation, such as searching for a flight number in an airline's departure schedule, binary search would be more efficient if the schedule was already sorted. Linear search would still be useful for smaller or unsorted lists because it does not require the data to be organized first. Overall, I learned that the best algorithm depends on the amount of data being searched and whether that data is already sorted.