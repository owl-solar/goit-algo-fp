import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# --- Foundation from Task 4 ---

class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph

def draw_tree(tree_root, title="Tree Traversal Visualization"):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)
    
    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}
    
    plt.figure(figsize=(10, 8))
    plt.title(title, fontsize=15)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors, font_weight='bold')
    plt.show()

# --- Task 5: Enhanced Visible Gradient Logic ---

def get_visible_gradient(step, total_steps):
    """
    Creates a high-contrast gradient.
    Step 0 is dark (#08306b), final step is very light (#deebf7).
    """
    if total_steps <= 1:
        return "#08306b"
        
    # Calculate interpolation between dark blue and light blue
    # This creates a more dramatic and visible transition
    ratio = step / (total_steps - 1)
    
    # RGB for dark blue (8, 48, 107) -> light blue (222, 235, 247)
    r = int(8 + (214 * ratio))
    g = int(48 + (187 * ratio))
    b = int(107 + (140 * ratio))
    
    return f'#{r:02x}{g:02x}{b:02x}'

def visualize_bfs(root):
    """BFS traversal using a queue to demonstrate 'Level-Order' visit."""
    if not root: return
    
    queue = deque([root])
    visited = []
    
    while queue:
        node = queue.popleft()
        visited.append(node)
        if node.left: queue.append(node.left)
        if node.right: queue.append(node.right)
            
    for i, node in enumerate(visited):
        node.color = get_visible_gradient(i, len(visited))
        
    draw_tree(root, title="BFS Traversal Order (Darkest = First)")

def visualize_dfs(root):
    """DFS traversal using a stack to demonstrate 'Depth-First' visit."""
    if not root: return
    
    stack = [root]
    visited = []
    
    while stack:
        node = stack.pop()
        visited.append(node)
        # Push right first so left is processed first
        if node.right: stack.append(node.right)
        if node.left: stack.append(node.left)
            
    for i, node in enumerate(visited):
        node.color = get_visible_gradient(i, len(visited))
        
    draw_tree(root, title="DFS Traversal Order (Darkest = First)")

# --- Execution ---

def build_test_tree():
    """Generates a sample binary tree."""
    root = Node(1)
    root.left, root.right = Node(2), Node(3)
    root.left.left, root.left.right = Node(4), Node(5)
    root.right.left, root.right.right = Node(6), Node(7)
    return root

if __name__ == "__main__":
    # Test BFS (Breadth-First)
    visualize_bfs(build_test_tree())
    
    # Test DFS (Depth-First)
    visualize_dfs(build_test_tree())