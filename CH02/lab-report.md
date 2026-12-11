# Lab Report — Chapter 2: Selection Sort

*Complete both sections and commit this file with your code.*

## Test Results
find_smallest([5, 3, 6, 2, 10]) = 3
find_smallest([1, 2, 3]) = 0
find_smallest([7]) = 0

selection_sort([5, 3, 6, 2, 10]) = [2, 3, 5, 6, 10]
selection_sort([]) = []
selection_sort([4, 4, 1]) = [1, 4, 4]

Original list after selection_sort([9, 1, 5]):
[9, 1, 5]

rank_artists(plays) =
['Radiohead', 'Kishore Kumar', 'Wilco',
 'Neutral Milk Hotel', 'Beck', 'The Strokes',
 'The Black Keys']
## Reflection Questions

1. **Explain selection sort to someone who has never programmed.**
   - Selection sort works by repeatedly finding the smallest number in a list and moving it into a new sorted list. For example, if we have [5, 3, 6, 2], we first find 2 and move it to the sorted list. Then we find 3, followed by 5 and 6. We repeat this process until all the numbers are sorted.
2. **Your list gets twice as long. Does selection sort do twice the work, or more?**
   -Selection sort does more than twice the work when the list gets twice as long. This is because it has to search through the remaining numbers during every pass. If the list doubles in size, the number of comparisons increases approximately four times. Selection sort has a time complexity of O(n²).

3. **Chapter 2 says arrays are used more often than linked lists in practice. Based on what you built, why would that be?**
Arrays are often used more than linked lists because they allow quick access to elements using their indexes. In my selection sort code, I can easily access elements using arr[i]. Arrays also make it easier to work with and organize data. Linked lists require following links between elements, which can make accessing specific elements slower.
