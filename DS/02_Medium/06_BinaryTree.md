# Binary Tree

## What it is
A hierarchical (non-linear) data structure where each node has **at most two
children** — commonly called `left` and `right`.

## Real world analogy
A family tree, but capped at 2 children per person. Or a company org chart
where every manager has at most 2 direct reports.

## Terminology
- **Root** — topmost node.
- **Leaf** — node with no children.
- **Height** — longest path from root to a leaf.
- **Depth of a node** — distance from root to that node.
- **Subtree** — a node and all its descendants.

## Types of Binary Trees
- **Full Binary Tree** — every node has 0 or 2 children (never just 1).
- **Complete Binary Tree** — all levels filled except possibly the last,
  which fills left to right (this is what a Heap uses).
- **Perfect Binary Tree** — all leaf nodes at the same depth, every internal
  node has exactly 2 children.
- **Balanced Binary Tree** — height is O(log n) — left and right subtree
  heights never differ by more than a small constant (e.g. AVL Tree).
- **Degenerate/Skewed Tree** — every node has only one child, essentially
  becomes a linked list. Worst case for performance.

## Traversals (the core operation on any tree)
1. **Preorder** (Root → Left → Right) — used to copy/clone a tree.
2. **Inorder** (Left → Root → Right) — gives sorted order IF it's a BST.
3. **Postorder** (Left → Right → Root) — used to delete a tree safely
   (children destroyed before parent).
4. **Level Order (BFS)** — visit level by level, using a Queue.

## Time Complexity
| Operation | Balanced Tree | Skewed Tree |
|-----------|-----------------|--------------|
| Traversal  | O(n)           | O(n)         |
| Search      | O(log n)      | O(n)         |
| Insert       | O(log n)     | O(n)         |

Note: a plain Binary Tree (not a BST) has NO ordering rule, so search is
always O(n) regardless of balance — balance only helps once there's an
ordering rule (see Binary Search Tree).

## Space Complexity
O(n) for the tree itself. O(h) extra for recursion stack during traversal,
where h = height (O(log n) if balanced, O(n) if skewed).

## When to use
- Representing hierarchical data (file systems, org charts, decision trees).
- As the base structure that BST, AVL, Heap, etc. are all built on top of.


## C++ Implementation

```cpp
// =============================================================
// BINARY TREE - basic node structure + all 4 traversal types
// This is a PLAIN binary tree (no ordering rule), built manually
// to demonstrate structure and traversal, not searching.
// =============================================================
#include <iostream>
#include <queue> // needed for level order traversal (BFS)
using namespace std;

struct TreeNode {
    int data;
    TreeNode* left;
    TreeNode* right;

    TreeNode(int val) {
        data = val;
        left = nullptr;
        right = nullptr;
    }
};

class BinaryTree {
public:
    TreeNode* root;

    BinaryTree() { root = nullptr; }

    // Preorder: Root -> Left -> Right
    // Use case: cloning a tree, prefix expression evaluation.
    void preorder(TreeNode* node) {
        if (node == nullptr) return; // base case: empty subtree, stop recursion
        cout << node->data << " ";
        preorder(node->left);
        preorder(node->right);
    }

    // Inorder: Left -> Root -> Right
    // Use case: gives sorted output on a BST specifically.
    void inorder(TreeNode* node) {
        if (node == nullptr) return;
        inorder(node->left);
        cout << node->data << " ";
        inorder(node->right);
    }

    // Postorder: Left -> Right -> Root
    // Use case: safely deleting a tree (children freed before parent).
    void postorder(TreeNode* node) {
        if (node == nullptr) return;
        postorder(node->left);
        postorder(node->right);
        cout << node->data << " ";
    }

    // Level Order (BFS): visit level by level using a Queue.
    // Unlike the other 3, this is NOT recursive by nature —
    // it needs a queue to remember "what's next" across levels.
    void levelOrder() {
        if (root == nullptr) return;

        queue<TreeNode*> q;
        q.push(root);

        while (!q.empty()) {
            TreeNode* current = q.front();
            q.pop();
            cout << current->data << " ";

            // enqueue children so they get processed after
            // everything currently in the queue (i.e. level by level)
            if (current->left != nullptr) q.push(current->left);
            if (current->right != nullptr) q.push(current->right);
        }
    }

    // Height = longest path from this node down to a leaf.
    // A leaf has height 0 (or 1, depending on convention — using 0 here
    // meaning "0 edges below it").
    int height(TreeNode* node) {
        if (node == nullptr) return -1; // empty tree has height -1
        int leftHeight = height(node->left);
        int rightHeight = height(node->right);
        return 1 + max(leftHeight, rightHeight);
    }

    // Count total nodes in the tree.
    int countNodes(TreeNode* node) {
        if (node == nullptr) return 0;
        return 1 + countNodes(node->left) + countNodes(node->right);
    }
};

int main() {
    BinaryTree tree;

    // Manually building this tree:
    //          1
    //        /   \
    //       2     3
    //      / \     \
    //     4   5     6
    tree.root = new TreeNode(1);
    tree.root->left = new TreeNode(2);
    tree.root->right = new TreeNode(3);
    tree.root->left->left = new TreeNode(4);
    tree.root->left->right = new TreeNode(5);
    tree.root->right->right = new TreeNode(6);

    cout << "Preorder: ";
    tree.preorder(tree.root);
    cout << "\n";

    cout << "Inorder: ";
    tree.inorder(tree.root);
    cout << "\n";

    cout << "Postorder: ";
    tree.postorder(tree.root);
    cout << "\n";

    cout << "Level Order: ";
    tree.levelOrder();
    cout << "\n";

    cout << "Height: " << tree.height(tree.root) << "\n"; // 2
    cout << "Total Nodes: " << tree.countNodes(tree.root) << "\n"; // 6

    return 0;
}

```

## 🚀 Advanced Systems & Architecture Insights

### 1. The Death of the Binary Tree
In systems programming, standard node-based Binary Trees are almost completely avoided. Why? Because every node is a separate heap allocation, leading to severe memory fragmentation and continuous **Cache Misses**. A flat Array/Vector is often faster for searching than a balanced Binary Search Tree for $N < 10,000$ purely due to CPU Cache mechanics.

### 2. Struct Memory Layout & Padding
A typical tree node looks like:
```cpp
struct Node {
    int data;       // 4 bytes
    Node* left;     // 8 bytes
    Node* right;    // 8 bytes
};
```
Due to **Memory Alignment**, the compiler will insert 4 bytes of invisible padding after `data` so the pointers align to 8-byte boundaries. The struct becomes 24 bytes instead of 20. In massive trees, ordering your struct fields by size (largest to smallest) can save megabytes of wasted padding space.

## 🔬 Hardware, Networking & OS Deep Dive

### 1. The Pointer Indirection Bottleneck
CPUs hide memory latency using **Stride Prefetchers**. If you access memory addresses $100, 104, 108$, the CPU realizes the pattern (+4) and preloads $112$ and $116$. 
Binary Trees defeat the prefetcher entirely. Address jumps are completely random ($104 ightarrow 8092 ightarrow 400$). The CPU pipeline stalls constantly, waiting hundreds of cycles for RAM fetches. This is why Binary Trees are practically extinct in latency-critical code.

### 2. Network Serialization: FlatBuffers vs Protobuf
If you must send a Tree over a TCP socket, you face Endianness (Byte Order) issues and pointer resolution.
- **Protobuf** traverses the tree, encoding it into a dense byte stream. The receiver allocates a brand new tree on the heap. (Slow).
- **FlatBuffers / Cap'n Proto** (used in game networking) construct the tree directly inside a pre-allocated byte buffer using relative integer offsets instead of absolute memory pointers. The entire buffer is sent over the wire. The receiver doesn't decode anything; it just casts the byte buffer to a pointer and uses it instantly with zero allocation overhead.

## 👑 Masterclass: Security, Scaling & Metaprogramming

### 1. 🛡️ Security: Cache-Timing (Side-Channel) Attacks
In cryptography, trees are often used to store keys or perform fast lookups. Because tree traversal times vary drastically based on the tree's shape and cache misses, an attacker can precisely measure the nanoseconds it takes a server to respond. By analyzing these microscopic timing differences (Timing Attacks), they can reconstruct the shape of the tree and extract the secret cryptographic keys without ever seeing the memory.

### 2. 🌍 Distributed Systems: Merkle Trees (Hash Trees)
How do you download a 50GB file via BitTorrent or verify a Blockchain without downloading the whole thing first? **Merkle Trees**. 
It's a Binary Tree where every leaf node is a hash of a chunk of data, and every parent node is a hash of its two children's hashes. The Root Hash uniquely identifies the entire 50GB dataset. If you download a corrupted chunk from a peer, you can traverse down from the Root Hash in $O(\log N)$ time to pinpoint and discard exactly which chunk was tampered with.
