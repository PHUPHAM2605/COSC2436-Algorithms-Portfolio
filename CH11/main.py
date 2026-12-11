"""
Lab: "Write It Down Once" -- Dynamic Programming
"""


def naive_knapsack(items, capacity, index, counter):
    counter[0] += 1

    if index >= len(items) or capacity <= 0:
        return 0

    weight, value = items[index]

    without_item = naive_knapsack(items, capacity, index + 1, counter)

    if weight <= capacity:
        with_item = value + naive_knapsack(items, capacity - weight, index + 1, counter)
        return max(without_item, with_item)

    return without_item


def dp_knapsack(items, capacity):
    # grid[i][j] is the most value you can fit in a bag of capacity j
    # using only the first i items from the items list.
    rows = len(items) + 1
    cols = capacity + 1
    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    for i in range(1, rows):
        weight, value = items[i - 1]
        for j in range(cols):
            without_item = grid[i - 1][j]
            if weight <= j:
                with_item = value + grid[i - 1][j - weight]
                grid[i][j] = max(without_item, with_item)
            else:
                grid[i][j] = without_item

    best_value = grid[rows - 1][cols - 1]
    return grid, best_value


def print_grid(grid):
    for row_index, row in enumerate(grid):
        print("row {}: {}".format(row_index, row))


def longest_common_substring(a, b):
    rows = len(a) + 1
    cols = len(b) + 1
    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    max_len = 0
    end_index = 0

    for i in range(1, rows):
        for j in range(1, cols):
            if a[i - 1] == b[j - 1]:
                grid[i][j] = grid[i - 1][j - 1] + 1
                if grid[i][j] > max_len:
                    max_len = grid[i][j]
                    end_index = i
            else:
                grid[i][j] = 0

    return a[end_index - max_len:end_index]


def longest_common_subsequence(a, b):
    rows = len(a) + 1
    cols = len(b) + 1
    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    for i in range(1, rows):
        for j in range(1, cols):
            if a[i - 1] == b[j - 1]:
                grid[i][j] = grid[i - 1][j - 1] + 1
            else:
                grid[i][j] = max(grid[i - 1][j], grid[i][j - 1])

    i, j = rows - 1, cols - 1
    result = []
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            result.append(a[i - 1])
            i -= 1
            j -= 1
        elif grid[i - 1][j] >= grid[i][j - 1]:
            i -= 1
        else:
            j -= 1

    result.reverse()
    return "".join(result)


if __name__ == "__main__":
    items = [
        (2, 3), (3, 4), (4, 5), (5, 6), (9, 10),
        (1, 1), (6, 7), (7, 8), (8, 9), (10, 11),
        (2, 2), (3, 3), (4, 4), (5, 5), (6, 6),
        (7, 7), (8, 8), (9, 9), (10, 10), (1, 2),
    ]
    capacity = 50

    print("Part 1: Measure the waste")

    last_naive_count = 0
    for n in [3, 10, 18]:
        subset = items[:n]
        counter = [0]
        naive_knapsack(subset, capacity, 0, counter)
        print(n)
        print(counter[0])
        last_naive_count = counter[0]

    # Growth pattern observed: the call count roughly doubles with each
    # added item. The naive recursion explores 2 choices (take/skip) per
    # item, so the total number of calls grows like 2**n.

    print()
    print("Part 2: Fill the grid instead")

    grid, best_value = dp_knapsack(items, capacity)
    print_grid(grid)
    print("Best value (DP, all 20 items):")
    print(best_value)

    rows = len(items) + 1
    cols = capacity + 1
    cell_count = rows * cols

    print()
    print("Naive call count (18 items):")
    print(last_naive_count)
    print("DP grid cells filled (20 items):")
    print(cell_count)
    print("The naive recursion redoes the same subproblems over and over;")
    print("the DP grid writes each subproblem's answer down exactly once.")

    print()
    print("Part 3: Point the same technique somewhere else")

    a = "hish"
    b1 = "fish"
    b2 = "vista"

    print("hish vs fish")
    print("longest common substring:")
    print(longest_common_substring(a, b1))
    print("longest common subsequence:")
    print(longest_common_subsequence(a, b1))

    print("hish vs vista")
    print("longest common substring:")
    print(longest_common_substring(a, b2))
    print("longest common subsequence:")
    print(longest_common_subsequence(a, b2))

    print()
    print("Why substring and subsequence can disagree:")
    print("Longest common substring requires the matching letters to be")
    print("consecutive in both strings, while longest common subsequence")
    print("only requires the letters to appear in the same relative order,")
    print("with gaps allowed.")

    print()
    print("Reflection: for the grid technique to work at all, a problem")
    print("must break into independent subproblems -- the answer to a")
    print("smaller piece cannot depend on choices made in a different,")
    print("unrelated piece. Other places this same idea shows up: spell")
    print("check suggestions, git diff, and DNA sequence alignment.")