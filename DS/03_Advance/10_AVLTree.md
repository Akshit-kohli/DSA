# AVL Tree (Self-Balancing BST)

## What it is
A Binary Search Tree that automatically **rebalances itself** after every
insertion/deletion so the height stays O(log n) — solving the BST's worst
case problem (becoming a skewed linked list).

Named after inventors **A**delson-**V**elsky and **L**andis.

## The Balance Factor
For every node:
```
balanceFactor = height(leftSubtree) - height(rightSubtree)
```
AVL Tree requires balanceFactor to always be **-1, 0, or 1**. If an insert
or delete pushes it outside that range, a **rotation** fixes it.

## The Four Rotation Cases
1. **Left-Left (LL)** — imbalance from inserting into left subtree's left
   child → fix with a single **Right Rotation**.
2. **Right-Right (RR)** — imbalance from inserting into right subtree's
   right child → fix with a single **Left Rotation**.
3. **Left-Right (LR)** — imbalance from inserting into left subtree's right
   child → fix with Left Rotation on the child, THEN Right Rotation on node.
4. **Right-Left (RL)** — mirror of LR → Right Rotation on child, then Left
   Rotation on node.

## Real world analogy
A tightrope walker constantly making tiny adjustments to stay balanced,
instead of letting themselves lean too far to one side and fall.

## Time Complexity
| Operation | AVL Tree (guaranteed) |
|-----------|--------------------------|
| Search     | O(log n)                |
| Insert      | O(log n)               |
| Delete       | O(log n)              |

This is the whole point — AVL guarantees O(log n) always, unlike a plain
BST which degrades to O(n) on sorted input.

## Space Complexity
O(n), plus O(1) extra per node to store height (or balance factor).

## AVL vs plain BST vs Red-Black Tree
| Aspect | Plain BST | AVL Tree | Red-Black Tree |
|--------|-----------|-----------|------------------|
| Worst case height | O(n) | O(log n) | O(log n) |
| Balance strictness | None | Very strict (fast lookups) | Looser (fewer rotations) |
| Best for | rarely used raw | read-heavy workloads | write-heavy workloads |

## When to use
- Search-heavy applications where lookups vastly outnumber
  insertions/deletions (databases, indexing) since AVL's stricter balance
  means faster searches at the cost of more rotations on write.


## C++ Implementation

```cpp
// =============================================================
// AVL TREE - self-balancing BST with all 4 rotation cases
// =============================================================
#include <iostream>
using namespace std;

struct AVLNode {
    int data;
    AVLNode* left;
    AVLNode* right;
    int height; // height of THIS node's subtree, stored for quick access

    AVLNode(int val) {
        data = val;
        left = nullptr;
        right = nullptr;
        height = 1; // a new leaf node has height 1
    }
};

class AVLTree {
public:
    AVLNode* root;
    AVLTree() { root = nullptr; }

    int getHeight(AVLNode* node) {
        if (node == nullptr) return 0;
        return node->height;
    }

    int getBalance(AVLNode* node) {
        if (node == nullptr) return 0;
        return getHeight(node->left) - getHeight(node->right);
    }

    // Right Rotation - fixes Left-Left imbalance.
    // Visual:
    //        y                x
    //       / \              / \
    //      x   T3   -->     T1  y
    //     / \                  / \
    //    T1  T2               T2 T3
    AVLNode* rightRotate(AVLNode* y) {
        AVLNode* x = y->left;
        AVLNode* T2 = x->right;

        x->right = y; // y becomes the right child of x
        y->left = T2;  // x's old right subtree becomes y's left subtree

        // heights must be updated bottom-up: y first (now lower), then x
        y->height = 1 + max(getHeight(y->left), getHeight(y->right));
        x->height = 1 + max(getHeight(x->left), getHeight(x->right));

        return x; // x is the new subtree root
    }

    // Left Rotation - fixes Right-Right imbalance. Mirror of rightRotate.
    AVLNode* leftRotate(AVLNode* x) {
        AVLNode* y = x->right;
        AVLNode* T2 = y->left;

        y->left = x;
        x->right = T2;

        x->height = 1 + max(getHeight(x->left), getHeight(x->right));
        y->height = 1 + max(getHeight(y->left), getHeight(y->right));

        return y;
    }

    AVLNode* insert(AVLNode* node, int value) {
        // Step 1: normal BST insert
        if (node == nullptr) return new AVLNode(value);

        if (value < node->data) {
            node->left = insert(node->left, value);
        } else if (value > node->data) {
            node->right = insert(node->right, value);
        } else {
            return node; // no duplicates
        }

        // Step 2: update height of this ancestor node
        node->height = 1 + max(getHeight(node->left), getHeight(node->right));

        // Step 3: check balance factor, decide if rotation is needed
        int balance = getBalance(node);

        // Left-Left case
        if (balance > 1 && value < node->left->data) {
            return rightRotate(node);
        }
        // Right-Right case
        if (balance < -1 && value > node->right->data) {
            return leftRotate(node);
        }
        // Left-Right case: left rotate the left child first, then right rotate
        if (balance > 1 && value > node->left->data) {
            node->left = leftRotate(node->left);
            return rightRotate(node);
        }
        // Right-Left case: right rotate the right child first, then left rotate
        if (balance < -1 && value < node->right->data) {
            node->right = rightRotate(node->right);
            return leftRotate(node);
        }

        return node; // already balanced, no rotation needed
    }

    void insert(int value) {
        root = insert(root, value);
    }

    void inorder(AVLNode* node) {
        if (node == nullptr) return;
        inorder(node->left);
        cout << node->data << "(h" << node->height << ") ";
        inorder(node->right);
    }
};

int main() {
    AVLTree tree;

    // Inserting in sorted order - this would make a PLAIN BST completely
    // skewed (a straight line, O(n) search). Watch AVL keep it balanced.
    int values[] = {10, 20, 30, 40, 50, 25};
    for (int v : values) {
        tree.insert(v);
    }

    cout << "Inorder with heights (proves tree stayed balanced): \n";
    tree.inorder(tree.root);
    cout << "\n";

    cout << "Root of tree after all insertions: " << tree.root->data << "\n";
    // Root should NOT be 10 (which is what a plain BST would give you
    // after sorted inserts) - AVL rotates to keep the root balanced.

    return 0;
}

```

## 🔬 Hardware, Networking & OS Deep Dive

### 1. Pointer Aliasing and Instruction Level Parallelism (ILP)
Advanced data structures heavily rely on traversing pointers or indices. However, if the compiler cannot mathematically prove that two pointers will never point to the same memory block, it disables **Instruction Level Parallelism (ILP)**. It forces the CPU to execute instructions sequentially instead of simultaneously across its multiple Execution Units (ALUs). Writing data structures with strict `__restrict` pointers or index-based flat arrays guarantees maximum IPC (Instructions Per Clock).

### 2. Virtual Memory Fragmentation & The MMU
When advanced structures allocate and deallocate dynamically sized blocks (like nodes in a Trie or Skip List), the heap becomes a Swiss cheese of free and used blocks. While the OS Virtual Memory maps these fragmented physical pages into seemingly contiguous virtual space, the background CPU MMU (Memory Management Unit) works overtime walking Page Tables. Advanced C++ architectures pre-allocate a massive monolithic slab of virtual memory at startup (`mmap` with `MAP_ANONYMOUS`) and manage it internally to completely eliminate OS-level fragmentation.

## 👑 Masterclass: Security, Scaling & Metaprogramming

### 1. 🌍 Distributed Systems: CRDTs (Conflict-Free Replicated Data Types)
When multiple people edit a Google Doc offline and reconnect, how does the server merge the changes without locking or overwriting data? They use **CRDTs**. These are highly specialized data structures (often complex trees or graphs) mathematically designed so that concurrent operations are commutative. No matter what order the network delivers the packets from different users, every node's data structure ultimately converges to the exact same state without central coordination.

### 2. 🛡️ Security: Memory Leaks & OOM Kills
Advanced structures with complex pointer logic (like Tries or Skip Lists) are prone to memory leaks if custom destructors fail to traverse all paths correctly during an exception throw. In a server environment, a leak of just a few kilobytes per request will silently consume all RAM over days or weeks. The Linux kernel's **OOM (Out-Of-Memory) Killer** will brutally terminate the process without warning, leading to catastrophic downtime. Modern systems mandate RAII (Resource Acquisition Is Initialization) and Smart Pointers to mathematically guarantee memory cleanup.
