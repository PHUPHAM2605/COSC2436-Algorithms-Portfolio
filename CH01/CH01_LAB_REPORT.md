# Lab Report — Chapter 1: Binary Search

*Complete both sections and commit this file with your code.*

## Test Results
Sample list search for 67: linear found index 9 in 10 steps; binary found index 9 in 2 steps.

Book sizes (worst case):
128  -> 7 steps  (naive formula: 8)
256  -> 8 steps  (naive formula: 9)
1024 -> 10 steps (naive formula: 11)
2048 -> 11 steps (naive formula: 12)

Growth comparison (worst case):
n=10       linear=10       binary=3
n=100      linear=100      binary=6
n=1000     linear=1000     binary=9
n=10000    linear=10000    binary=13
n=100000   linear=100000   binary=16
n=1000000  linear=1000000  binary=19
the linear line rises in a straight diagonal (proportional to n), while the binary line barely climbs at all as n grows by factors of 10 — that's the O(n) vs O(log n) gap made visible.
## Reflection Questions

1. **Explain binary search to someone who has never programmed.**
Imagine you're looking up a name in a phone book. Instead of starting on page one and reading every name until you find it, you flip straight to the middle of the book. You check the name on that page — if the name you want comes alphabetically before it, you know it can't be in the second half, so you throw that half away and repeat the process on the first half. If it comes after, you throw away the first half instead. Each time you check a page, you cut the amount of book you still have to search in half, so you zero in on the right name in just a handful of guesses instead of flipping through page by page.
2. **Doubling the list adds only one step to binary search. Why does that happen?**
  Every single guess in binary search cuts the remaining search space exactly in half, so the number of steps it takes is really just "how many times can I cut this list in half before there's only one item left?" That's what my code is doing every time through the while loop — it recalculates mid and throws away half the range by moving low or high. When you double the size of the list, you're really just adding one more "half" for it to chop through before it runs out of items — the rest of the halving still happens the same way it did before. That's exactly what I saw in my output: going from 1024 to 2048 items only took the step count from 10 to 11, and going from 128 to 256 only took it from 7 to 8. Doubling the input size costs exactly one extra loop iteration, which is the whole reason binary search scales so much better than linear search as lists get huge.
3. **Where does binary search show up in real software?**
Binary search shows up anywhere software needs to quickly find something in data that's already sorted. Database indexes use it to locate rows without scanning the whole table, version control tools like Git use git bisect to binary-search through commit history to find the exact commit that introduced a bug, and many programming languages ship a built-in binary search function (like Python's bisect module) for searching sorted lists or arrays efficiently. It's also the basic idea behind things like autocomplete and dictionary lookups, where the underlying data is kept sorted specifically so it can be searched this fast.
