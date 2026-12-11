# Lab Report — Chapter 6: Breadth-First Search

*Complete both sections and commit this file with your code.*

## Test Results

Does anyone in my network know Python? True
Does anyone know astronomy? False
Hops to nearest manufacturing contact: 2
Hops to nearest python contact: 3
Hops to nonexistent skill: -1
Path to manufacturing contact: ['you', 'bob', 'anuj']
## Reflection Questions

1. **Explain breadth-first search to someone who has never programmed.**
   - Say you need to find someone who can fix your bike. You start by asking your own friends. If none of them can do it, you ask each friend to name their friends, and you ask those people. If that doesn't work, you go one step further, to friends of friends of friends. You always finish asking everyone at the current distance before you move on to anyone farther away. That's breadth-first search: you search outward from yourself in rings, nearest people first.
The queue is the waiting list of people you still need to ask. When you ask someone and they can't help, you add their friends to the back of the list. You always ask whoever is at the front. Because your own friends were added before their friends, they get asked first, and people at the same distance from you are all asked before anyone farther away. That first-in, first-out order is what keeps the search going ring by ring.
A nice side effect is that the first person you find with the skill is as close to you as possible, which is why the same method can also report the number of hops and the shortest chain of people.
2. **Two people in your network each know the other. Walk through what happens without the `searched` set.**
Suppose alice and bob each list the other as a contact, and we're looking for a skill that neither has (or that nobody has).
The queue holds alice. I ask her, and she doesn't have the skill, so I add her contacts to the back of the queue. The queue now holds bob.
I ask bob. He doesn't have the skill either, so I add his contacts to the back of the queue. His contact is alice, so the queue now holds alice.
I ask alice again, and add bob. Then I ask bob again, and add alice. This repeats forever.
Nobody new is ever added, so the queue never empties, and the while loop never ends. The program hangs. I tested this on my network. Without the searched set, a search for a skill nobody has never finished (I stopped it after 100,000 steps), while a search for Python still worked, because it found sam before the loop could take over. The cycle in my real network is peggy -> you, which sends the search back to the start through alice, bob, and claire again and again.
The searched set is a list of everyone I've already asked. Before I ask anyone, I check the set, and if they're on it I skip them. Each person is processed only once, so the search always reaches an end.
3. **Where does this show up in real software?**
   -"People you may know" on a social network maps directly onto this lab.
The people are the nodes, and the friendships are the connections, just like my network dictionary.
The people suggested to you are usually your friends of friends, the people exactly 2 hops away. A breadth-first search starting from you finds them in order of closeness: your friends first, then their friends.
The searched set matters here too. It keeps the search from suggesting you to yourself, and from listing the same person again every time they show up through a different mutual friend.
The same search can report how many mutual connections you share with someone, which is a strong sign they're worth suggesting.
