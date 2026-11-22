# Unit 6 Discussion: Dictionaries as Hash Tables

## Overview

This assignment uses Python dictionaries to demonstrate hash table behavior.

## Learning Objectives

- Insert key-value pairs
- Retrieve values efficiently
- Update existing values
- Remove entries
- Understand hashing concepts

## Requirements

1. Create and populate a dictionary.
2. Demonstrate lookup operations.
3. Demonstrate update operations.
4. Demonstrate delete operations.
5. Test edge cases.
6. Create a real-world scenario.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain how hash tables behave, what collisions are, and how hash tables can improve efficiency.

While completing this assignment, I learned how Python dictionaries function as hash tables and how to use them to store, retrieve, update, and delete information. I also learned how useful dictionaries can be in real-world situations, such as keeping track of plants and wildlife at a nature conservation center. One thing I found helpful was learning how methods like .get() and .pop() can handle situations where a key does not exist without causing unnecessary errors.
One challenge I encountered was understanding how to handle missing keys and how updating a dictionary differs from adding a completely new entry. I worked through this by testing different operations and observing how the dictionary changed after each one.
Hash tables work by using a hash function to convert keys into locations where their values can be stored. A collision happens when two different keys are assigned to the same location. Python handles these collisions internally so that information can still be retrieved correctly. Overall, hash tables improve efficiency because they allow information to be accessed without having to search through every entry individually.
