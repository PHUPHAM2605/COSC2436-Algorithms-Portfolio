# Lab Report — Chapter 3: Recursion

*Complete both sections and commit this file with your code.*

## Test Results

=== Searching for notes.txt ===
-> entering: /root
  -> entering: /root/readme.txt
  <- exiting: /root/readme.txt
  -> entering: /root/docs
    -> entering: /root/docs/notes.txt
    <- exiting: /root/docs/notes.txt (FOUND!)
  <- exiting: /root/docs
<- exiting: /root
Result: /root/docs/notes.txt

=== Searching for missing.txt ===
-> entering: /root
  -> entering: /root/readme.txt
  <- exiting: /root/readme.txt
  -> entering: /root/docs
    -> entering: /root/docs/notes.txt
    <- exiting: /root/docs/notes.txt
    -> entering: /root/docs/archive
      -> entering: /root/docs/archive/old.txt
      <- exiting: /root/docs/archive/old.txt
    <- exiting: /root/docs/archive
  <- exiting: /root/docs
  -> entering: /root/empty_folder
  <- exiting: /root/empty_folder
<- exiting: /root
Result: None

=== Counting files ===
-> entering: root
  -> entering: readme.txt
  <- exiting: readme.txt
  -> entering: docs
    -> entering: notes.txt
    <- exiting: notes.txt
    -> entering: archive
      -> entering: old.txt
      <- exiting: old.txt
    <- exiting: archive
  <- exiting: docs
  -> entering: empty_folder
  <- exiting: empty_folder
<- exiting: root
Total files: 3

=== Total size ===
-> entering: root
  -> entering: readme.txt
  <- exiting: readme.txt
  -> entering: docs
    -> entering: notes.txt
    <- exiting: notes.txt
    -> entering: archive
      -> entering: old.txt
      <- exiting: old.txt
    <- exiting: archive
  <- exiting: docs
  -> entering: empty_folder
  <- exiting: empty_folder
<- exiting: root
Total size: 370

=== Tree view ===
root
  readme.txt
  docs
    notes.txt
    archive
      old.txt
  empty_folder
## Reflection Questions

1. **Explain recursion to someone who has never programmed.**
   - Recursion is when a function calls itself to solve a problem by breaking it into smaller problems. For example, imagine opening a box that contains smaller boxes. You keep opening each box until you reach one that does not contain any more boxes. That last box represents the base case because there is nothing left to open. Once the base case is reached, the process stops and the program returns the results.

2. **An empty folder is a legitimate base case, not an error. Why does treating it as an error break the program?**
An empty folder is a normal part of a file system because it simply contains no files or subfolders. If the program treats an empty folder as an error, it may stop unexpectedly or crash when it encounters one. For example, the empty_folder in my program has no contents, but the recursive functions can still process it correctly. It returns zero files and zero bytes without causing an error. This allows the program to continue searching and counting other folders.
3. **A folder nested 10,000 levels deep would crash your code. Why?**
A folder nested 10,000 levels deep could crash the program because Python has a maximum recursion depth. Every time a recursive function calls itself, Python adds another function call to the call stack. When the number of nested calls becomes too large, Python raises a RecursionError. This happens because the program uses too much call-stack space. One solution would be to use an iterative approach with a stack instead of recursion.
