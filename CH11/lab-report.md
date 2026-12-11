# Lab Report — Chapter 11: Dynamic Programming

*Complete both sections and commit this file with your code.*

## Test Results

Part 1: Measure the waste
3
15
10
2040
18
332408

Part 2: Fill the grid instead
row 0: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
row 1: [0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]
row 2: [0, 0, 3, 4, 4, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7]
row 3: [0, 0, 3, 4, 5, 7, 8, 9, 9, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12]
row 4: [0, 0, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 15, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18]
row 5: [0, 0, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 15, 18, 18, 19, 20, 22, 23, 24, 25, 25, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28]
row 6: [0, 1, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 19, 20, 22, 23, 24, 25, 26, 28, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29]
row 7: [0, 1, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 25, 26, 26, 28, 29, 30, 31, 32, 33, 35, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36]
row 8: [0, 1, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 37, 38, 39, 40, 41, 43, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44]
row 9: [0, 1, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 44, 45, 46, 47, 48, 49, 50, 52, 53, 53, 53, 53, 53, 53]
row 10: [0, 1, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 44, 45, 46, 47, 48, 49, 50, 52, 53, 54, 55, 56, 57, 58]
row 11: [0, 1, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 44, 45, 46, 47, 48, 49, 50, 52, 53, 54, 55, 56, 57, 58]
row 12: [0, 1, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 44, 45, 46, 47, 48, 49, 50, 52, 53, 54, 55, 56, 57, 58]
row 13: [0, 1, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 44, 45, 46, 47, 48, 49, 50, 52, 53, 54, 55, 56, 57, 58]
row 14: [0, 1, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 44, 45, 46, 47, 48, 49, 50, 52, 53, 54, 55, 56, 57, 58]
row 15: [0, 1, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 44, 45, 46, 47, 48, 49, 50, 52, 53, 54, 55, 56, 57, 58]
row 16: [0, 1, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 44, 45, 46, 47, 48, 49, 50, 52, 53, 54, 55, 56, 57, 58]
row 17: [0, 1, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 44, 45, 46, 47, 48, 49, 50, 52, 53, 54, 55, 56, 57, 58]
row 18: [0, 1, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 44, 45, 46, 47, 48, 49, 50, 52, 53, 54, 55, 56, 57, 58]
row 19: [0, 1, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 44, 45, 46, 47, 48, 49, 50, 52, 53, 54, 55, 56, 57, 58]
row 20: [0, 2, 3, 5, 6, 7, 9, 10, 11, 12, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24, 25, 27, 28, 29, 30, 31, 32, 33, 35, 36, 37, 38, 39, 40, 41, 42, 44, 45, 46, 47, 48, 49, 50, 51, 52, 54, 55, 56, 57, 58, 59]
Best value (DP, all 20 items):
59
Naive call count (18 items):
332408
DP grid cells filled (20 items):
1071
The naive recursion redoes the same subproblems over and over;
the DP grid writes each subproblem's answer down exactly once.
Part 3: Point the same technique somewhere else
hish vs fish
longest common substring:
ish
longest common subsequence:
ish
hish vs vista
longest common substring:
is
longest common subsequence:
is
Why substring and subsequence can disagree:
Longest common substring requires the matching letters to be
consecutive in both strings, while longest common subsequence
only requires the letters to appear in the same relative order,
with gaps allowed.
Reflection: for the grid technique to work at all, a problem
must break into independent subproblems -- the answer to a
smaller piece cannot depend on choices made in a different,
unrelated piece. Other places this same idea shows up: spell
check suggestions, git diff, and DNA sequence alignment.

## Reflection Questions

1. **Explain dynamic programming to someone who has never programmed.**
   - Imagine you have to add up a long list of prices by hand, and halfway through you realize you'll need the same partial total over and over again. You could redo the same additions from scratch every time, or you could write the partial total on a sticky note the first time and just read it off the note afterwards. Dynamic programming is the sticky-note approach: solve each small piece of a problem once, write the answer down, and look it up whenever you need it again.
In my lab, the question was how to pack a bag to get the most value. The slow way tries every combination of items, and it keeps asking the same small questions again and again ("what's the best I can do with the first 5 items and 20 pounds of room?"). With 18 items, that took 332,408 calls. The faster way fills in a table, where each cell holds the answer to one small question. Every cell is worked out from cells that are already filled in, and the final answer ends up in the last cell. For the same kind of problem, the table needed only 1,071 cells.
2. **What has to be true about a problem for the grid to work at all?**
   - The problem has to break down into smaller subproblems that don't depend on each other. Each cell in the grid should be answerable from the cells before it, and the answer shouldn't change based on choices made somewhere unrelated. In my knapsack grid, grid[i][j] means "the most value I can get from the first i items in a bag of size j." That answer only depends on the cell above it and one cell to the left in the row above, and it doesn't care how those cells were reached. That's what makes it safe to fill each cell once and never revisit it.
It also helps if the same subproblems keep coming up, which is the "overlap" that the naive recursion wasted so much time on. If every subproblem were different, writing the answers down wouldn't save anything.
If the pieces did depend on each other, a cell's answer could change after it was filled in, and the table would give wrong answers. For a problem like that, the grid technique doesn't apply.
3. **Where does this show up in real software?**
   - DNA sequence comparison is a good example, and it maps onto the longest-common-subsequence grid from this lab.
Each DNA strand is a string of letters (A, C, G, T), just like my two words.
The cell grid[i][j] holds how many bases can be matched, in order, between the first i letters of one strand and the first j letters of the other.
When two letters match, the cell is the diagonal cell plus 1, and when they don't, it carries forward the better of the cell above or the cell to the left, which is exactly my subsequence rule. Gaps are allowed, which is right for DNA, since a mutation can insert or delete letters.
Walking back through the grid recovers which letters line up. When I ran my function on the DNA-style strings GATTACA and GCATGCU, it returned GATC, meaning those four bases appear in both strands in the same order.
Real DNA tools use more advanced versions of this idea that score matches, mismatches and gaps differently, but they are built on the same grid, with each cell filled in once from its neighbors. That matters because real DNA strands can be millions of letters long, and trying every possible alignment would be impossible.
