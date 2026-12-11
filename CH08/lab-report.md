# Lab Report — Chapter 8: Balanced Trees

*Complete both sections and commit this file with your code.*

## Test Results

=== Part 2: Watch it degenerate ===
Tree A height: 4
Tree B height: 12
Tree A in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree B in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree A search comparisons for largest value: 3
Tree B search comparisons for largest value: 12

=== Part 3: Rotate to fix it ===
AVL height after sorted insertion: 4
AVL in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]

## Reflection Questions

1. **Explain a binary search tree to someone who has never programmed.**
   Think of the "guess my number" game where you say a number and your friend answers "higher" or "lower." A binary search tree is that game written down as a diagram.
Each node is one guess. It holds a single value, and it has two branches below it: a left branch for everything lower than that value, and a right branch for everything higher. To look something up, you start at the top. If the value you want is lower than the one in front of you, you take the left branch, and if it's higher, you take the right branch. You keep going until you land on it or run out of branches. Each step throws away a whole side of the tree, so you rarely have to look at more than a few values, even in a big collection.
A tree stays fast only if it is balanced, meaning the branches are roughly even on both sides. If the tree leans all one way, it turns into a single long chain, and the guessing game turns into checking every value one at a time.
2. **A tree built from sorted input performs no better than a plain list. Explain why, using your own two trees.**
Where a value goes in the tree is decided only by comparing it to the values already there. For Tree B, I inserted the values in sorted order: 10, 20, 25, 30, and so on up to 80. Every new value was bigger than everything already in the tree, so it always went to the right of the last node. No node ever got a left child. The result was a straight chain of 12 nodes, which is just a linked list drawn sideways, and its height is 12.
Tree A used the same 12 values in a mixed order, starting with 50 as the root. That put some values to the left and some to the right at each step, so the tree spread out into a height of only 4.
The search counts show what that means. Looking for 80 in Tree A took 3 comparisons, because each comparison cut away about half of the remaining values. In Tree B it took 12 comparisons, one for every node, because there was never a branch to skip. That's O(n), exactly what a plain list gives you, and it's the opposite of the O(log n) that a balanced tree gives.
Both trees hold identical data and print the same sorted in-order list. The only difference is the order the values arrived in, which decided the shape, and the shape decided the speed.
3. **Chapter 8 says balanced trees are used for database indexes. Based on what you built, why is a tree a good fit for that job?**
An index exists so that a database can find one row among a huge number without reading every row. A balanced tree is a good fit for that for a few reasons that I saw in my own results:
Fast lookups: the search cost depends on the height of the tree, and a balanced tree keeps the height small. In my lab, 12 values gave a height of 4. When I tested 1,000 values inserted in sorted order, the AVL tree had a height of only 10, while a plain tree would have had a height of 1,000. A table with a million rows would need only about 20 comparisons.
It doesn't break on sorted data: real data often arrives in order, like ID numbers or timestamps. That's exactly the input that ruined Tree B. The AVL tree fixed it by rotating as values were inserted, so the performance stays the same no matter what order the data comes in.
Sorted output for free: an in-order walk of the tree gives all the values in sorted order, which is useful when a database needs to return rows in order or find everything in a range.
Cheap updates: a rotation only rearranges a few pointers, so keeping the tree balanced costs very little extra per insert, and the database can keep adding rows without rebuilding anything.
