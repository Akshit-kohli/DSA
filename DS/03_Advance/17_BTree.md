# B-Tree

## What it is
A self-balancing, **multi-way** search tree (each node can hold MULTIPLE
keys and have MORE than 2 children), designed for systems that read data
in large blocks — like disks and databases — instead of one key at a time.

A BST/AVL is optimized for in-memory comparisons. A B-Tree is optimized to
minimize the NUMBER OF DISK READS, since each node read pulls in an entire
block of keys at once.

## Real world analogy
A dictionary with tabs on the side (A-C, D-F, G-I...). Instead of a strict
binary "left or right" decision at every step, you jump straight to a wide
range of possible entries at once, then narrow down within that chunk.

## Structure (for a B-Tree of order `m`)
- Each node can have up to `m-1` keys and `m` children.
- Each node (except root) must have at least `⌈m/2⌉ - 1` keys — this
  minimum-fill rule is what keeps the tree balanced and wide instead of tall.
- Keys within a node are kept sorted.
- All leaves are at the SAME depth (unlike a BST, which can be skewed).

## Why "wide and shallow" beats "narrow and deep" for disk-based storage
Reading from disk is thousands of times slower than reading from RAM. What
matters for disk-backed structures isn't the number of COMPARISONS, it's
the number of DISK BLOCK READS (tree height). A B-Tree with a high branching
factor (say, 100 children per node) keeps the tree height extremely small
even for millions of records — a BST of the same size would be far taller,
requiring far more disk reads.

## Time Complexity
| Operation | Time |
|-----------|------|
| Search     | O(log n) — but with a MUCH smaller constant/height than a BST |
| Insert      | O(log n) |
| Delete       | O(log n) |

## Space Complexity
O(n)

## B-Tree vs B+ Tree (quick note)
A **B+ Tree** is a common variant where ALL actual data lives only in the
leaf nodes (internal nodes store only keys for navigation), and leaves are
linked together in a list — making range queries ("give me everything
between X and Y") very fast via a simple leaf traversal. Most real database
indexes (MySQL InnoDB, PostgreSQL) actually use B+ Trees, not plain B-Trees.

## Where it's used
- Database indexes (MySQL, PostgreSQL, Oracle).
- File systems (NTFS, HFS+, ext4 variants).
- Any system where data lives on disk and minimizing I/O matters more than
  minimizing raw comparison count.

## When to use
Storage-backed systems with large datasets that don't fit in memory, where
disk/page reads are the real bottleneck, not CPU comparisons.


## C++ Implementation

```cpp
// =============================================================
// B-TREE - minimum degree t (order = 2t), insert + search
// Each node holds between t-1 and 2t-1 keys.
// =============================================================
#include <iostream>
#include <vector>
using namespace std;

class BTreeNode {
public:
    vector<int> keys;             // sorted keys stored in this node
    vector<BTreeNode*> children;  // child pointers (empty if leaf)
    bool isLeaf;
    int minDegree; // t: minimum number of children a non-root node must have

    BTreeNode(int t, bool leaf) {
        minDegree = t;
        isLeaf = leaf;
    }

    // Search a key starting from this node. O(log n) overall,
    // since each node narrows the search range significantly
    // (branching factor up to 2t, not just 2).
    bool search(int key) {
        int i = 0;
        while (i < (int)keys.size() && key > keys[i]) {
            i++; // find first key >= target, or reach the end
        }

        if (i < (int)keys.size() && keys[i] == key) {
            return true; // found it directly in this node
        }

        if (isLeaf) {
            return false; // no children to descend into, key doesn't exist
        }

        return children[i]->search(key); // descend into the correct child range
    }

    // Splits a FULL child of this node at index `childIndex`.
    // Called BEFORE descending into a full child during insertion,
    // to guarantee we never insert into an already-full node.
    void splitChild(int childIndex, BTreeNode* fullChild) {
        BTreeNode* newNode = new BTreeNode(fullChild->minDegree, fullChild->isLeaf);
        int t = minDegree;

        // newNode takes the LARGER half of fullChild's keys
        for (int i = 0; i < t - 1; i++) {
            newNode->keys.push_back(fullChild->keys[i + t]);
        }

        // if not a leaf, newNode also takes the corresponding children
        if (!fullChild->isLeaf) {
            for (int i = 0; i < t; i++) {
                newNode->children.push_back(fullChild->children[i + t]);
            }
        }

        // the MIDDLE key of fullChild moves UP into this (parent) node
        int middleKey = fullChild->keys[t - 1];

        // shrink fullChild down to just its smaller half
        fullChild->keys.resize(t - 1);
        if (!fullChild->isLeaf) {
            fullChild->children.resize(t);
        }

        // insert newNode as a child of this node, right after fullChild
        children.insert(children.begin() + childIndex + 1, newNode);
        // insert the promoted middle key into this node's key list
        keys.insert(keys.begin() + childIndex, middleKey);
    }

    // Inserts into a node that is GUARANTEED to be non-full
    // (the caller always splits full nodes before recursing here).
    void insertNonFull(int key) {
        int i = keys.size() - 1;

        if (isLeaf) {
            // shift keys right to make room, then insert in sorted position
            keys.push_back(0); // placeholder to grow the vector
            while (i >= 0 && keys[i] > key) {
                keys[i + 1] = keys[i];
                i--;
            }
            keys[i + 1] = key;
        } else {
            // find which child to descend into
            while (i >= 0 && keys[i] > key) {
                i--;
            }
            i++;

            // if that child is full, split it first
            if ((int)children[i]->keys.size() == 2 * minDegree - 1) {
                splitChild(i, children[i]);
                if (keys[i] < key) {
                    i++; // key might now belong in the newly split-off node
                }
            }
            children[i]->insertNonFull(key);
        }
    }

    void printTree(int depth) {
        cout << string(depth * 2, ' ') << "[";
        for (int k : keys) cout << k << " ";
        cout << "]\n";
        for (BTreeNode* child : children) {
            child->printTree(depth + 1);
        }
    }
};

class BTree {
private:
    BTreeNode* root;
    int minDegree; // t

public:
    BTree(int t) {
        minDegree = t;
        root = nullptr;
    }

    bool search(int key) {
        if (root == nullptr) return false;
        return root->search(key);
    }

    // Insertion always starts by checking if the ROOT is full,
    // since that's the only case that increases tree HEIGHT.
    void insert(int key) {
        if (root == nullptr) {
            root = new BTreeNode(minDegree, true);
            root->keys.push_back(key);
            return;
        }

        if ((int)root->keys.size() == 2 * minDegree - 1) {
            // root is full: create a new root, split old root as its child.
            // this is the ONLY way a B-Tree grows in height.
            BTreeNode* newRoot = new BTreeNode(minDegree, false);
            newRoot->children.push_back(root);
            newRoot->splitChild(0, root);
            root = newRoot;
        }
        root->insertNonFull(key);
    }

    void printTree() {
        if (root != nullptr) root->printTree(0);
    }
};

int main() {
    BTree tree(3); // minimum degree t=3, so each node holds up to 5 keys

    int values[] = {10, 20, 5, 6, 12, 30, 7, 17, 3, 25};
    for (int v : values) {
        tree.insert(v);
    }

    cout << "B-Tree structure (indented by depth):\n";
    tree.printTree();

    cout << "\nSearch 6: " << (tree.search(6) ? "Found" : "Not Found") << "\n";
    cout << "Search 99: " << (tree.search(99) ? "Found" : "Not Found") << "\n";

    return 0;
}

```

## 🚀 Advanced Systems & Architecture Insights

### 1. The undisputed King of Databases
Why do SQL databases (PostgreSQL, MySQL) and File Systems (NTFS, ext4) use B-Trees instead of Red-Black Trees or Hash Tables?
**Disk I/O**. Reading from a Hard Drive (or SSD) is millions of times slower than RAM. Disks read data in blocks (usually 4KB or 8KB Pages). 
A B-Tree node is perfectly engineered to be exactly the size of one OS Disk Page (4096 bytes). Thus, a single disk read fetches hundreds of keys at once. A massive database of billions of rows can be searched in just 3 or 4 disk reads, whereas a Binary Tree would require 30+ disk reads.

### 2. Cache-Line B-Trees in RAM
Even for purely in-memory data, B-Trees are often faster than Binary Trees. If you set the B-Tree node size to exactly 64 bytes (the size of a CPU Cache Line), the CPU can fetch an entire node, do a quick binary search inside it (in L1 cache), and jump to the next child. This completely minimizes L1/L2 cache misses compared to standard BSTs.

## 🔬 Hardware, Networking & OS Deep Dive

### 1. Direct I/O and OS Page Cache Bypass
Normally, reading a B-Tree node from a database file goes through the OS Page Cache. If the OS needs RAM, it might evict your hot B-Tree root node to swap.
High-end databases (Oracle, PostgreSQL) use **`O_DIRECT`** (Direct I/O) in Linux to completely bypass the OS kernel's caching mechanism. They manage their own hyper-optimized block buffers in user-space, guaranteeing that the B-Tree's internal nodes are pinned in physical RAM and never swapped out to the SSD.

### 2. SSD Write Amplification
SSDs do not write single bytes; they write entire blocks (e.g., 512KB). If you update a single 4-byte key in a B-Tree node, the OS writes the 4KB page, but the SSD hardware must erase and rewrite a full 512KB block. This is **Write Amplification**, which destroys SSD lifespans. 
**Low-Level Fix:** Modern databases use **LSM-Trees (Log-Structured Merge Trees)** instead of B-Trees for write-heavy workloads (like Cassandra or RocksDB), because LSM-Trees only do massive sequential append-writes, playing perfectly into how NAND Flash memory physics work.

## 👑 Masterclass: Security, Scaling & Metaprogramming

### 1. 🌍 Distributed Systems: CRDTs (Conflict-Free Replicated Data Types)
When multiple people edit a Google Doc offline and reconnect, how does the server merge the changes without locking or overwriting data? They use **CRDTs**. These are highly specialized data structures (often complex trees or graphs) mathematically designed so that concurrent operations are commutative. No matter what order the network delivers the packets from different users, every node's data structure ultimately converges to the exact same state without central coordination.

### 2. 🛡️ Security: Memory Leaks & OOM Kills
Advanced structures with complex pointer logic (like Tries or Skip Lists) are prone to memory leaks if custom destructors fail to traverse all paths correctly during an exception throw. In a server environment, a leak of just a few kilobytes per request will silently consume all RAM over days or weeks. The Linux kernel's **OOM (Out-Of-Memory) Killer** will brutally terminate the process without warning, leading to catastrophic downtime. Modern systems mandate RAII (Resource Acquisition Is Initialization) and Smart Pointers to mathematically guarantee memory cleanup.
