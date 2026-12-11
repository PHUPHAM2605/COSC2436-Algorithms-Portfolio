# Lab Report — Chapter 4: Quicksort

*Complete both sections and commit this file with your code.*

## Test Results

shape             strategy    result
------------------------------------------------
unsorted          first       0.002364 s
unsorted          random      0.001249 s
sorted            first       RecursionError
sorted            random      0.001028 s
reverse sorted    first       RecursionError
reverse sorted    random      0.001067 s
## Reflection Questions

1. **Explain quicksort to someone who has never programmed.**
   - Imagine a big pile of papers that you need to put in order by last name. Instead of sorting the whole pile at once, you pick one paper out of the pile. Then you go through the rest and make two smaller piles: one for names that come before that paper's name alphabetically, and one for names that come after.
The paper you picked is the pivot. It is the paper everything else gets compared against, and it decides which pile each of the other papers goes into.
Now you do the exact same thing to each smaller pile: pick a paper, split into "before" and "after", and keep going. Once a pile has only one paper or none, there's nothing left to sort, and that's where you stop. To finish, you stack everything in order: the "before" pile, then the pivot, then the "after" pile. Because every pile has been sorted the same way, the whole stack ends up in order.
2. **A random pivot usually avoids the worst case. Why does randomness help here?**
The worst case happens when the pivot is always the smallest or largest item in its pile. Then each split puts everything on one side, so a list of n items needs about n levels of recursion and a lot more work. With a first pivot, the pivot is decided by where things happen to sit in the list, so certain inputs reliably cause this. Sorted and reverse-sorted lists do, and they are very common in real data. My benchmark showed it: first crashed with a RecursionError on both.A random pivot isn't tied to the order of the input. No particular input is reliably bad, because the pivot can land anywhere. The chance of picking a bad pivot over and over, many times in a row, is very small. Most picks land somewhere in the middle and split the pile into reasonably balanced pieces, so the recursion stays shallow (about log n levels) and the total work stays near n log n. In my run, random sorted the sorted and reverse-sorted lists in about 0.001 s each.
Randomness doesn't make the worst case impossible, only very unlikely, and no specific input can be set up to trigger it.
3. **Where does sorting show up in software you actually use?**
One everyday example is a contacts app, which shows your contacts in alphabetical order by name. Every time you add a contact, or switch between sorting by first or last name, the app is sorting a list. File managers do the same when you sort by name, date, or size, and so do streaming apps when you sort a playlist by title or artist.
Sorting also makes other things faster. In my own program, binary_search_recursive only works on a sorted list: it checks the middle item and throws away half the list each step. A contacts app can find "Martinez" quickly for the same reason. Sorting is done once so that every search afterward is quick.
(Python's built-in sorted() is not quicksort. It uses a different algorithm called Timsort. My program still uses it to check that my quicksort's output is right.)
