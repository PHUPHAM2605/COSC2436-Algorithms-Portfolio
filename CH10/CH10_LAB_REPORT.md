# Lab Report — Chapter 10: Greedy Algorithms

*Complete both sections and commit this file with your code.*

## Test Results

Part 1: Scheduled classes
[('Art', 9.0, 10.0), ('Math', 10.0, 11.0), ('Music', 11.0, 12.0)]
Part 2: Greedy knapsack choice
[('stereo', 3000, 4)]
Part 2: Greedy knapsack value
3000
Part 2: Brute-force knapsack choice
[('laptop', 2000, 3), ('guitar', 1500, 1)]
Part 2: Brute-force knapsack value
3500
Part 2: Gap between brute force and greedy
500
Part 3: Stations chosen by greedy set cover
['kone', 'ktwo', 'kthree', 'kfive']
Part 3: Number of subsets an exact solver checks for n=5
32
Part 3: Number of subsets an exact solver checks for n=20
1048576
Part 3: Number of subsets an exact solver checks for n=100
1267650600228229401496703205376

## Reflection Questions

1. **Explain the greedy strategy to someone who has never programmed.**
   - Say you're packing a suitcase, and you have a pile of things you want to bring. A greedy way of packing is to make each decision by looking only at what seems best right now: pick up the most useful item, put it in, then pick the next most useful item that still fits, and so on until the suitcase is full. You never go back and unpack something to try a different arrangement.
Filling a schedule works the same way. In my scheduling part, the rule was: of the classes that don't clash with what I've already picked, always take the one that finishes earliest. I never second-guess a choice once I've made it
Greedy is popular because it's simple and fast. You make one quick decision at a time instead of checking every possible combination. The catch is that it only gives the best answer for some problems. For others it gives an answer that's decent but not the best, which my knapsack results show.
2. **Greedy was perfect for scheduling and wrong for the knapsack. What changed about the problem?**
In scheduling, the greedy choice is safe. Taking the class that ends soonest can never hurt, because it uses up the least amount of time and leaves the most room for everything after it. Any best schedule can swap its first class for this one without losing a class. So each choice stays consistent with the best overall answer. I also checked it by testing the greedy schedule against every possible combination on 300 random sets of classes, and it always matched.
The knapsack changes that in two ways:
Each item has two competing attributes, value and weight. Greedy looked only at value, so it grabbed the stereo (worth 3000) without noticing that it uses up all 4 pounds of space. The choice that looked best right now (highest value) blocked the better combination later (laptop + guitar, 3500).
Items are all-or-nothing. You can't take half a stereo to fill the leftover space. If you could take pieces of items, a greedy rule of "best value per pound first" would give the exact answer.
So what changed is that picking the best-looking item now blocks better combinations later. In scheduling, an early choice never took away anything that mattered.
3. **You already wrote a greedy algorithm in an earlier lab — building the Huffman tree in Chapter 7 repeatedly merges the two lowest-frequency nodes. Is that one exactly optimal, or an approximation?**
Huffman's algorithm is exactly optimal, not an approximation. It produces a code with the smallest possible total length for the given letter frequencies (among codes that give each letter its own code). This was proven by David Huffman in 1952.
It works for the same reason the scheduling greedy works: the choice is safe. The two least frequent letters always belong at the deepest level of some best tree, so merging them first never prevents the best answer. The same argument then applies to each merged group, one step at a time. That's different from the knapsack, where taking the most valuable item first can block a better combination.
If two nodes have the same frequency, the algorithm can pick either, which can give a different-looking tree. But every one of those trees has the same total length, so none of them is worse than the others.
By contrast, the set cover from this lab is a case where greedy is only an approximation. It happened to find the smallest answer (4 stations) in my example, but there's no guarantee of that for every input. For a problem like that, where exact solving means checking 2^n subsets, a fast greedy answer that is close to the best is often the practical choice.
