"""
LC 133. Clone Graph
Difficulty: Medium
Pattern: DFS/BFS with map
LeetCode: https://leetcode.com/problems/clone-graph/

Deep clone an undirected graph node.

Hint:
    Hashmap old_node -> new_node; DFS/BFS cloning neighbors.
"""
# LC provides a Node class; we'll define one inline.
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors or []


def clone_graph(node: Node) -> Node:
    # Your code here
    pass


if __name__ == "__main__":
    a = Node(1); b = Node(2); c = Node(3); d = Node(4)
    a.neighbors = [b, d]; b.neighbors = [a, c]; c.neighbors = [b, d]; d.neighbors = [a, c]
    clone = clone_graph(a)
    print(clone.val if clone else None)  # expected 1
