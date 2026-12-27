# Independent practice exercises

These are extension tasks, not completed portfolio claims. Write the solution yourself, then use the checked modules as references. Start with the normal input, then test empty, negative, duplicate or invalid values where applicable.

| Topic | Exercise | Example check |
|---|---|---|
| Basics | Write a function returning the largest of three integers without using max. | (10, 3, 8) → 10; ties should work |
| Number problems | Generate prime numbers in an inclusive interval. | 10–20 → 11, 13, 17, 19 |
| Number problems | Count the digits of a number using a while loop instead of string conversion. | -100 → 3; 0 → 1 |
| Strings | Return the most frequent word; break ties alphabetically. | "b a b a" → a |
| Collections | Find the second-largest distinct number without sorting. | [5, 5, 4, 1] → 4 |
| Algorithms | Modify binary search to return the first occurrence in a sorted list with duplicates. | [1, 2, 2, 2], target 2 → index 1 |
| OOP | Add a Circle subclass with a validated radius and area method. | radius 2 → approximately 12.566 |
| File I/O | Count nonempty lines in a UTF-8 text file. | empty file → 0 |
| Guessing game | Add a counter for completed games, wins and losses in the current session. | exiting without a completed game preserves counts |
| Student analysis | Report the number of records per group. | sample CSV → A: 3, B: 3 |
| NumPy | Compute row and column means for a 3×3 array. | Compare with manual calculation. |
| Pandas | Group the synthetic students by group and compare the count and mean. | A: 3, B: 3; verify against the CLI. |

## Complexity reference

The following describes the implementations in [algorithms.py](../practice/algorithms.py). Auxiliary space excludes the input and includes a returned copy where noted.

| Algorithm | Time | Auxiliary space | Assumptions |
|---|---|---|---|
| Linear search | O(n) worst case | O(1) | No sorting required |
| Binary search | O(log n) worst case | O(1) | Ascending sorted input |
| Bubble sort | O(n²) worst case, O(n) already sorted | O(n) | Copies input before sorting |
| Trial-division prime check | O(√n) divisor trials | O(1) | Integer n ≥ 2; ignores integer bit-operation costs |

## Interview preparation

For each task, explain the input/output contract, why the algorithm is correct, its edge cases, and how you would test it. The new reference solutions are AI-assisted; independently completing and explaining these tasks is more valuable than memorizing them.
