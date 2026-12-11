# Lab Report — Chapter 7: Trees and Huffman Coding

*Complete both sections and commit this file with your code.*

## Test Results
=== Part 1: Directory Traversal ===
BFS order:
root
docs
media
web
notes.txt
todo.txt
draft.docx
photo.png
song.mp3
index.html
style.css

DFS order:
root
docs
notes.txt
todo.txt
draft.docx
media
photo.png
song.mp3
web
index.html
style.css
=== Part 2: DFS vs BFS Shortest Path ===
DFS found target: target (took the FAR path)
BFS found target: target (took the CLOSE path)
=== Part 3: Huffman Coding ===
Frequencies: {'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1}
Codes: {'a': '0', 'c': '100', 'd': '101', 'r': '110', 'b': '111'}
Encoded bitstring: 01111100100010101111100
Decoded text: abracadabra
Huffman bits: 23  vs  fixed-width bits: 88

## Reflection Questions

1. **Explain the difference between BFS and DFS to someone who has never programmed.**
   - Imagine you've lost your keys somewhere in a building with several floors, and each floor has several rooms.
BFS (breadth-first) is searching floor by floor. You check everything on the first floor, then everything on the second floor, and so on. You always finish looking at everything at one level before you go deeper. The nearest places get searched first, so if the keys are close to the entrance, you find them quickly.
DFS (depth-first) is following one hallway to its end. You pick a hallway, go through the first door, then through the next door inside that, and keep going as deep as you can. Only when you hit a dead end do you back up and try the next door. You might walk a very long way down one path even though the keys were sitting right near the entrance on another.
My directory output shows the difference. BFS listed root, then docs, media and web (the whole first level), and then the files. DFS listed root, docs, and all of the files inside docs before it ever got to media.
Which one is better depends on the question. If you want the closest match, use BFS (that's why BFS finds the short path in Part 2). If you just want to explore everything inside one branch before moving on, DFS is simpler.
2. **Why do frequent letters get shorter codes? Use your own code table.**
The letter a appears 5 times out of 11, far more than any other letter, so it gets the shortest possible code, a single bit. Every time a appears, we save bits, and since a appears the most, that saves the most total bits.
The reason it works this way is how the tree is built. Huffman repeatedly takes the two least frequent items and merges them under a new node. The rare letters get merged first, so they end up at the bottom of the tree, deeper down, which means longer codes. The most frequent letter is merged last, so it stays near the top of the tree with a short code.
The totals show the savings: a costs 5 × 1 = 5 bits, b and r cost 2 × 3 = 6 bits each, and c and d cost 1 × 3 = 3 bits each. That adds up to 23 bits, compared with 88 bits if every letter used 8 bits.
One thing worth noticing is that b and r (used twice) end up with 3-bit codes, the same length as c and d (used once). Huffman doesn't promise that every more frequent letter is strictly shorter, only that the total length is as small as possible.
3. **Your decoder reads a stream of bits with no separators and still gets it right. Why is there never any ambiguity?**
In a Huffman tree, the letters are stored only at the leaves (the ends of the branches), never at the nodes in the middle. A code is the path from the root down to a leaf: 0 for left and 1 for right.
Since a leaf has no branches below it, no code can be the beginning of another code. This is called a prefix-free code. In my table, a is 0, and every other code starts with 1, so 0 can't be mistaken for the start of anything else. The codes 100, 101, 110, 111 are all the same length and all different, so none of them is the start of another.
That's why the decoder needs no separators. It starts at the root and follows one bit at a time. The moment it lands on a leaf, it knows the letter, because no longer code could have started with that path. It writes the letter down, jumps back to the root, and starts fresh on the next bit.
