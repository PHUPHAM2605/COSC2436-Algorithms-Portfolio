# Lab Report — Chapter 9: Dijkstra's Algorithm

*Complete both sections and commit this file with your code.*

## Test Results
Part 1: Book's warm-up graph ===
Costs: {'start': inf, 'a': 5, 'b': 2, 'finish': 6}
Parents: {'start': None, 'a': 'b', 'b': 'start', 'finish': 'a'}
Path: start -> b -> a -> finish
Part 2: Twin Peaks -> Golden Gate Bridge ===
BFS fewest-hops path: twin_peaks -> a -> b -> golden_gate
BFS hop count: 3
Dijkstra lowest-cost path: twin_peaks -> c -> d -> e -> golden_gate
Dijkstra total cost: 12
Part 3: Breaking Dijkstra with negative weights ===
Costs: {'start': inf, 'a': 2, 'b': -8, 'finish': 6}
Parents: {'start': None, 'a': 'start', 'b': 'a', 'finish': 'b'}
Path: start -> a -> b -> finish
Reported cost to finish: 6
True cheapest cost (by hand): 2 + (-10) + 5 = -3
## Reflection Questions

1. **Explain Dijkstra's algorithm to someone who has never programmed.**
   - Imagine planning a drive across a city where every road has a travel time. You keep a notebook listing the fastest time you’ve found so far to reach each intersection, and who you came from. At first you only know the roads leaving your house, so you write those down. Then you repeat one rule: go to the intersection with the smallest time in your notebook that you haven’t checked yet, and look at every road leaving it. If driving through this intersection gets you to a neighbor faster than what’s in your notebook, you cross out the old time and write the new one, along with where you came from. Once you’ve checked an intersection, you consider it settled and never look at it again. When there’s nothing left to check, the notebook holds the fastest time to everywhere. To get the actual route, you start at your destination and follow the “came from” notes back to your house, then read that list in reverse.
2. **Why does the algorithm always pick the cheapest unprocessed node next, instead of going in order?**
Picking the cheapest unprocessed node is what makes it safe to treat that node’s cost as final. If every other unprocessed node costs at least as much, then any other route to the cheapest node would have to pass through one of those nodes first, and with non-negative weights, adding more edges can only add cost. So no cheaper route can show up later. Going in some arbitrary order would finalize nodes whose costs could still improve, and we’d get wrong answers or have to redo work. This is also why negative weights break it: a negative edge lets a later, more expensive-looking node produce a cheaper route, which is what happened to b in Part 3, where b was finalized at cost 1 and later dropped to -8.
3. **Where does the "cost" on an edge come from in real routing software, and how does changing what you measure change the answer without changing the algorithm?**
In real routing software, edge costs come from data about the road or link: distance from map data, travel time from speed limits and live traffic, tolls, fuel use, or in computer networks, latency or bandwidth. Someone decides which of those to measure and turns it into a number on each edge. The algorithm only ever adds up the numbers and picks the smallest, so it doesn’t know or care what they mean. Part 2 shows this: BFS counts every edge as 1, so it picks the 3-hop route (30 minutes), while Dijkstra uses travel time and picks the 4-hop route (12 minutes). Same map, different measurement, different “shortest” path. Switching from time to distance or toll cost would change the answer the same way, without touching the algorithm. The one constraint is that the measurement can’t produce negative costs, or Dijkstra’s greedy assumption stops holding.
