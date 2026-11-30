# WEEK-10: ALPHA-BETA PRUNING
# Game tree representation
game_tree = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "G"],
    "D": [10, 9],
    "E": [14, 18],
    "F": [5, 4],
    "G": [50, 3]
}
visited_nodes = []
pruned_nodes = []
# Function to display tree structure
def display_tree():
    print("Game Tree Structure:\n")
    print(" A (MAX)")
    print(" / \\")
    print(" B (MIN) C (MIN)")
    print(" / \\ / \\")
    print(" D (MAX) E (MAX) F (MAX) G (MAX)")
    print(" / \\ / \\ / \\ / \\")
    print(" 10 9 14 18 5 4 50 3")
# Function to collect leaves from a subtree
def collect_leaves(node):
    if isinstance(node, int):
        return [node]
    result = []
    for child in game_tree[node]:
        result.extend(collect_leaves(child))
    return result
# Display alpha and beta neatly
def show_value(value):
    if value == float('inf'):
        return "inf"
    if value == float('-inf'):
        return "-inf"
    return str(value)
# Alpha-Beta Pruning function
def alpha_beta(node, depth, alpha, beta, maximizing):
    # Check whether the node is a leaf
    if isinstance(node, int):
        visited_nodes.append(node)
        print(" " * depth +
              "Reached leaf with value:", node)
        return node
    node_type = "MAX" if maximizing else "MIN"
    print("Exploring", node_type, "node", node,
          "(depth=" + str(depth) + "),",
          "alpha=" + show_value(alpha) + ",",
          "beta=" + show_value(beta))
    children = game_tree[node]
    if maximizing:
        best_value = float('-inf')
        for index, child in enumerate(children):
            print(" " * depth,
                  "--> Exploring child", child, "of", node)
            result = alpha_beta(
                child, depth + 1, alpha, beta, False
            )
            best_value = max(best_value, result)
            alpha = max(alpha, best_value)
            print(" " * depth,
                  "Updated MAX", node,
                  ": value =", best_value,
                  ", alpha =", show_value(alpha),
                  ", beta =", show_value(beta))
            # Check pruning condition
            if alpha >= beta:
                remaining = children[index + 1:]
                for item in remaining:
                    pruned_nodes.extend(collect_leaves(item))
                print(" " * depth,
                      "Cutoff at MAX node", node,
                      "(alpha >= beta)")
                break
        return best_value
    else:
        best_value = float('inf')
        for index, child in enumerate(children):
            print(" " * depth,
                  "--> Exploring child", child, "of", node)
            result = alpha_beta(
                child, depth + 1, alpha, beta, True
            )
            best_value = min(best_value, result)
            beta = min(beta, best_value)
            print(" " * depth,
                  "Updated MIN", node,
                  ": value =", best_value,
                  ", alpha =", show_value(alpha),
                  ", beta =", show_value(beta))
            # Check pruning condition
            if beta <= alpha:
                remaining = children[index + 1:]
                for item in remaining:
                    pruned_nodes.extend(collect_leaves(item))
                print(" " * depth,
                      "Cutoff at MIN node", node,
                      "(beta <= alpha)")
                break
        return best_value


# Main program
display_tree()

print("\nStarting Alpha-Beta Search...\n")

final_value = alpha_beta(
    "A", 0,
    float('-inf'),
    float('inf'),
    True
)

print("\n======================================")
print(" FINAL RESULT")
print("======================================")

print("Best value at Root A (MAX):", final_value)
print("Visited leaf values:", visited_nodes)
print("Pruned leaf values:", pruned_nodes)

print("Total visited leaves:", len(visited_nodes))
print("Total pruned leaves:", len(pruned_nodes))

print("\nOptimal path: A -> B -> D -> 10")
print("Alpha-Beta Pruning completed successfully.")

