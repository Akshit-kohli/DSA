# Binary Search Tree (BST)

## What it is
A Binary Tree with an **ordering rule**:
- Everything in the LEFT subtree of a node is SMALLER than the node.
- Everything in the RIGHT subtree of a node is GREATER than the node.
- This rule applies recursively to every subtree, not just the root.

This ordering is what makes search fast — at each node you can discard
an entire half of the remaining tree, similar to binary search on an array.

## Real world analogy
A phone book search where at each step you decide "is the name I want
before or after this page?" and skip half the remaining pages each time.

## Time Complexity
| Operation | Balanced BST | Skewed BST (worst case) |
|-----------|----------------|---------------------------|
| Search     | O(log n)      | O(n)                      |
| Insert      | O(log n)     | O(n)                      |
| Delete       | O(log n)    | O(n)                      |

A BST becomes skewed (basically a linked list) if you insert already-sorted
data, e.g. inserting 1,2,3,4,5 in order — every node only gets a right child.
This is exactly why AVL / Red-Black Trees exist (self-balancing).

## Space Complexity
O(n)

## Deletion — the tricky part
Three cases when deleting a node:
1. **Leaf node** — just remove it.
2. **One child** — replace the node with its child.
3. **Two children** — replace the node's value with its **inorder successor**
   (smallest value in the right subtree) OR **inorder predecessor** (largest
   in left subtree), then delete that successor/predecessor node instead.

## Inorder traversal gives sorted order
Because of the BST property, doing an Inorder traversal (Left, Root, Right)
always visits nodes in ascending sorted order — a nice free side effect.

## When to use
- You need fast search/insert/delete AND sorted order traversal.
- Building a dynamic set/map where data changes often.

## When NOT to use
- Data is likely to be inserted in sorted order without balancing → use
  AVL Tree or Red-Black Tree instead to guarantee O(log n).


## C++ Implementation

```cpp
// =============================================================
// BINARY SEARCH TREE (BST) - insert, search, delete (all 3 cases),
// and inorder traversal to prove it gives sorted output.
// =============================================================
#include <iostream>
using namespace std;

struct BSTNode {
    int data;
    BSTNode* left;
    BSTNode* right;

    BSTNode(int val) {
        data = val;
        left = nullptr;
        right = nullptr;
    }
};

class BST {
public:
    BSTNode* root;

    BST() { root = nullptr; }

    // Public wrapper so caller doesn't need to pass root manually.
    void insert(int value) {
        root = insertHelper(root, value);
    }

    // Recursive insert: go left if smaller, right if bigger,
    // until we find an empty spot (nullptr) to place the new node.
    BSTNode* insertHelper(BSTNode* node, int value) {
        if (node == nullptr) {
            return new BSTNode(value); // found the empty spot
        }

        if (value < node->data) {
            node->left = insertHelper(node->left, value);
        } else if (value > node->data) {
            node->right = insertHelper(node->right, value);
        }
        // if value == node->data, we do nothing (no duplicates)

        return node;
    }

    // Search: same left/right decision logic as insert.
    // O(log n) on a balanced tree because we discard half the
    // remaining nodes at every step.
    bool search(BSTNode* node, int value) {
        if (node == nullptr) return false;
        if (node->data == value) return true;

        if (value < node->data) return search(node->left, value);
        return search(node->right, value);
    }

    // Finds the smallest value in a subtree — used for deletion's
    // "two children" case (inorder successor = leftmost node of right subtree).
    BSTNode* findMin(BSTNode* node) {
        while (node->left != nullptr) {
            node = node->left;
        }
        return node;
    }

    void deleteValue(int value) {
        root = deleteHelper(root, value);
    }

    BSTNode* deleteHelper(BSTNode* node, int value) {
        if (node == nullptr) return nullptr; // value not found, nothing to do

        if (value < node->data) {
            node->left = deleteHelper(node->left, value);
        } else if (value > node->data) {
            node->right = deleteHelper(node->right, value);
        } else {
            // FOUND the node to delete. Now handle 3 cases:

            // Case 1: leaf node (no children) - just delete it
            if (node->left == nullptr && node->right == nullptr) {
                delete node;
                return nullptr;
            }

            // Case 2: only one child - replace node with that child
            if (node->left == nullptr) {
                BSTNode* temp = node->right;
                delete node;
                return temp;
            }
            if (node->right == nullptr) {
                BSTNode* temp = node->left;
                delete node;
                return temp;
            }

            // Case 3: two children - find inorder successor
            // (smallest value in right subtree), copy its value here,
            // then delete that successor node from the right subtree.
            BSTNode* successor = findMin(node->right);
            node->data = successor->data; // copy value up
            node->right = deleteHelper(node->right, successor->data); // remove duplicate
        }
        return node;
    }

    // Proves the BST property: this always prints in sorted order.
    void inorder(BSTNode* node) {
        if (node == nullptr) return;
        inorder(node->left);
        cout << node->data << " ";
        inorder(node->right);
    }
};

int main() {
    BST tree;

    // Insert unsorted values - BST auto-organizes them by comparison
    int values[] = {50, 30, 70, 20, 40, 60, 80};
    for (int v : values) {
        tree.insert(v);
    }

    cout << "Inorder (sorted): ";
    tree.inorder(tree.root);
    cout << "\n";

    cout << "Search 40: " << (tree.search(tree.root, 40) ? "Found" : "Not Found") << "\n";
    cout << "Search 99: " << (tree.search(tree.root, 99) ? "Found" : "Not Found") << "\n";

    tree.deleteValue(20); // leaf case
    cout << "After deleting 20 (leaf): ";
    tree.inorder(tree.root);
    cout << "\n";

    tree.deleteValue(30); // one child case (only 40 left under it now)
    cout << "After deleting 30 (one child): ";
    tree.inorder(tree.root);
    cout << "\n";

    tree.deleteValue(50); // two children case (root itself)
    cout << "After deleting 50 (two children, root): ";
    tree.inorder(tree.root);
    cout << "\n";

    return 0;
}

```

## 🚀 Advanced Systems & Architecture Insights

*(See Binary Tree insights regarding Cache Locality and Memory Padding).*

### 1. Pointer Tagging (Stealing Bits)
In 64-bit architectures, pointers are 64 bits (8 bytes). However, modern CPUs only actually use the lower 48 bits for addressing memory. The top 16 bits, and often the bottom 2-3 bits (because heap allocations are usually 8-byte aligned), are guaranteed to be zero.
Advanced systems (like the V8 JavaScript Engine or Linux Kernel Red-Black trees) use **Pointer Tagging**: they hijack those unused bottom bits to store metadata (like the Red/Black color flag) directly inside the pointer itself! This saves 8 full bytes per node (since adding a single `bool color` would otherwise add 8 bytes due to alignment padding).

## 🔬 Hardware, Networking & OS Deep Dive

### 1. Branch Prediction & The CPU Pipeline
A CPU Pipeline has 15-20 stages. When traversing a BST, the CPU evaluates `if (val < node->val)`. Because the data is spread out, the CPU's Branch Predictor tries to guess which way you will go to keep the pipeline full.
If it guesses wrong (a Branch Misprediction), it must flush the entire 20-stage pipeline, costing ~15-20 wasted clock cycles. In heavily randomized BSTs, branch prediction drops to ~50% accuracy (no better than a coin flip), causing constant pipeline flushes. 
**Low-level optimization:** Replacing branches with bitwise arithmetic or `CMOV` (Conditional Move) assembly instructions to make the traversal branchless.

### 2. Memory Alignment & Bus Bandwidth
A BST node with `int data` (4 bytes) and two 64-bit pointers (16 bytes) totals 20 bytes. Due to 8-byte alignment, it pads to 24 bytes. When the CPU fetches this node over the 64-bit Memory Bus, it requires multiple bus cycles. Shrinking pointers to 32-bits (if you guarantee the heap is < 4GB) using compiler flags (like `-mx32` in Linux) drops the node size to 12 bytes, drastically increasing bus throughput.

## 👑 Masterclass: Security, Scaling & Metaprogramming

### 1. 🌍 Distributed Systems: CRDTs (Conflict-Free Replicated Data Types)
When multiple people edit a Google Doc offline and reconnect, how does the server merge the changes without locking or overwriting data? They use **CRDTs**. These are highly specialized data structures (often complex trees or graphs) mathematically designed so that concurrent operations are commutative. No matter what order the network delivers the packets from different users, every node's data structure ultimately converges to the exact same state without central coordination.

### 2. 🛡️ Security: Memory Leaks & OOM Kills
Advanced structures with complex pointer logic (like Tries or Skip Lists) are prone to memory leaks if custom destructors fail to traverse all paths correctly during an exception throw. In a server environment, a leak of just a few kilobytes per request will silently consume all RAM over days or weeks. The Linux kernel's **OOM (Out-Of-Memory) Killer** will brutally terminate the process without warning, leading to catastrophic downtime. Modern systems mandate RAII (Resource Acquisition Is Initialization) and Smart Pointers to mathematically guarantee memory cleanup.
