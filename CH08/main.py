"""
Lab: "Out of Balance" -- Binary Search Trees and Why Shape Matters
"""


class BSTNode:
    """A single node in a binary search tree."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def insert(root, value):
    """Recursive BST insertion. Equal values go to the right subtree."""
    if root is None:
        return BSTNode(value)

    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)

    return root


def search(root, value):
    """Return (found, comparisons), counting every node visited."""
    # This mirrors Chapter 1's binary search: each comparison throws away
    # about half of the remaining candidates, except that we move through
    # child pointers instead of computing a middle index.
    comparisons = 0
    node = root

    while node is not None:
        comparisons += 1
        if node.value == value:
            return (True, comparisons)
        elif value < node.value:
            node = node.left
        else:
            node = node.right

    return (False, comparisons)


def height(root):
    """Height of a tree: empty = 0, single node = 1."""
    if root is None:
        return 0
    return 1 + max(height(root.left), height(root.right))


def in_order(root, result=None):
    """Recursive in-order DFS: left, node, right."""
    if result is None:
        result = []

    if root is None:
        return result

    in_order(root.left, result)
    result.append(root.value)
    in_order(root.right, result)

    return result


def compare_bst_shapes():
    mixed_order = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45, 65]
    sorted_order = sorted(mixed_order)
    largest_value = max(mixed_order)

    tree_a = None
    tree_b = None

    for value in mixed_order:
        tree_a = insert(tree_a, value)

    for value in sorted_order:
        tree_b = insert(tree_b, value)

    height_a = height(tree_a)
    height_b = height(tree_b)
    in_order_a = in_order(tree_a)
    in_order_b = in_order(tree_b)
    found_a, comparisons_a = search(tree_a, largest_value)
    found_b, comparisons_b = search(tree_b, largest_value)

    print("Tree A height:", height_a)
    print("Tree B height:", height_b)
    print("Tree A in-order:", in_order_a)
    print("Tree B in-order:", in_order_b)
    print("Tree A search comparisons for largest value:", comparisons_a)
    print("Tree B search comparisons for largest value:", comparisons_b)

    # Sorted input is the worst case for a plain BST: every new value is
    # always greater than everything already inserted, so the tree only
    # ever grows a right child, never branching. The result is a straight
    # chain -- functionally a linked list -- so searching it costs O(n)
    # instead of the O(log n) a balanced tree would give us.

    return tree_a, tree_b


def balance_factor(node):
    """height(left) - height(right); a healthy AVL node is -1, 0, or 1."""
    if node is None:
        return 0
    return height(node.left) - height(node.right)


def rotate_right(node):
    """Single right rotation (fixes the LL case)."""
    # Before:                After:
    #       node                pivot
    #      /                   /    \
    #   pivot                 A     node
    #   /    \                       /
    #  A      B                     B
    pivot = node.left
    node.left = pivot.right
    pivot.right = node
    return pivot


def rotate_left(node):
    """Single left rotation (fixes the RR case)."""
    # Before:              After:
    #  node                  pivot
    #     \                 /    \
    #     pivot           node    B
    #     /    \            \
    #    A      B            A
    pivot = node.right
    node.right = pivot.left
    pivot.left = node
    return pivot


def rotate_left_right(node):
    """Double rotation for the LR case (provided, no need to modify)."""
    node.left = rotate_left(node.left)
    return rotate_right(node)


def rotate_right_left(node):
    """Double rotation for the RL case (provided, no need to modify)."""
    node.right = rotate_right(node.right)
    return rotate_left(node)


def avl_insert(root, value):
    """Insert like a BST, then rebalance on the way back up the call stack."""
    if root is None:
        return BSTNode(value)

    if value < root.value:
        root.left = avl_insert(root.left, value)
    else:
        root.right = avl_insert(root.right, value)

    balance = balance_factor(root)

    if balance > 1 and value < root.left.value:        # LL
        return rotate_right(root)
    if balance < -1 and value >= root.right.value:     # RR
        return rotate_left(root)
    if balance > 1 and value >= root.left.value:       # LR
        return rotate_left_right(root)
    if balance < -1 and value < root.right.value:      # RL
        return rotate_right_left(root)

    return root


if __name__ == "__main__":
    print("=== Part 2: Watch it degenerate ===")
    tree_a, tree_b = compare_bst_shapes()

    print()
    print("=== Part 3: Rotate to fix it ===")
    mixed_order = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45, 65]
    sorted_order = sorted(mixed_order)

    avl_root = None
    for value in sorted_order:
        avl_root = avl_insert(avl_root, value)

    print("AVL height after sorted insertion:", height(avl_root))
    print("AVL in-order:", in_order(avl_root))