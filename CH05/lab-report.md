# Lab Report — Chapter 5: Hash Tables

*Complete both sections and commit this file with your code.*

## Test Results

555-1234
Not found
Allowed to vote
Already voted!
Allowed to vote
MISS: http://site.test/home
Contents of http://site.test/home
MISS: http://site.test/about
Contents of http://site.test/about
HIT: http://site.test/home
Contents of http://site.test/home
MISS: http://site.test/contact
Contents of http://site.test/contact
HIT: http://site.test/home
Contents of http://site.test/home
10
20
None
0.6
6
3
8
4

## Reflection Questions

1. **Explain a hash table to someone who has never programmed.**
   - A hash table is like a lobby with many mailboxes. Each mailbox has a number, and every person has a specific mailbox where their information is stored. A hash function works like the system that decides which mailbox should receive each person's information. When we need to find something, the hash function helps us go directly to the correct location instead of checking every mailbox. This makes finding information much faster.

2. **Chapter 5 says lookups are fast "on average." When is that not true, and what makes it go wrong?**
Lookups are not always fast when too many keys end up in the same slot. This is called a collision. When many collisions happen, the hash table must search through a longer chain to find the correct value. This makes lookups slower. A poor hash function or too many items compared to the number of slots can cause this problem. A good hash function helps distribute keys more evenly and reduces collisions.
3. **Your page cache avoided repeating expensive work. Where have you seen caching in software you use?**
I have seen caching in web browsers and applications that I use every day. For example, when I visit a website more than once, my browser can store images and other information so the website loads faster the next time. Video streaming applications can also cache content to reduce loading times and interruptions. Caching saves time because the software does not have to retrieve or calculate the same information repeatedly.
