"""Display four traversals of the binary tree in Problem 2."""

from collections import deque


class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def build_tree():
    """Reproduce the tree shown in the assignment image."""
    nodes = {value: Node(value) for value in range(1, 32)}

    for value in range(1, 16):
        nodes[value].left = nodes[2 * value]
        nodes[value].right = nodes[2 * value + 1]

    return nodes[1]


def pre_order(node):
    if node is None:
        return

    yield node.value
    yield from pre_order(node.left)
    yield from pre_order(node.right)


def in_order(node):
    if node is None:
        return

    yield from in_order(node.left)
    yield node.value
    yield from in_order(node.right)


def post_order(node):
    if node is None:
        return

    yield from post_order(node.left)
    yield from post_order(node.right)
    yield node.value


def level_order(root):
    if root is None:
        return

    queue = deque([root])

    while queue:
        node = queue.popleft()
        yield node.value

        if node.left is not None:
            queue.append(node.left)

        if node.right is not None:
            queue.append(node.right)


def main():
    root = build_tree()

    traversals = {
        "1": ("Pre-order", pre_order),
        "2": ("In-order", in_order),
        "3": ("Post-order", post_order),
        "4": ("Level-order", level_order),
    }

    print("1. Pre-order")
    print("2. In-order")
    print("3. Post-order")
    print("4. Level-order")
    print("5. Show all traversals")
    print("0. Exit")

    while True:
        try:
            choice = input("\nChoose a traversal (0-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nProgram ended.")
            return

        if choice == "0":
            print("Program ended.")
            return

        if choice == "5":
            selected = traversals.values()
        elif choice in traversals:
            selected = [traversals[choice]]
        else:
            print("Invalid choice. Enter a number from 0 to 5.")
            continue

        for label, traverse in selected:
            result = " -> ".join(str(value) for value in traverse(root))
            print(f"\n{label}: {result}", flush=True)


if __name__ == "__main__":
    main()