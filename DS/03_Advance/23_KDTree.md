# K-D Tree (K-Dimensional Tree)

## What it is
A generalization of a Binary Search Tree for organizing points in
**k-dimensional space** (2D, 3D, or more), enabling efficient spatial
queries like "find the nearest point to X" or "find all points inside
this rectangle."

Instead of comparing by a single key like a normal BST, a K-D Tree
**alternates which dimension it splits on** at each depth level.

## Real world analogy
Organizing a city map first by EAST-WEST position at the top level, then
by NORTH-SOUTH at the next level down, then back to EAST-WEST, and so on —
each split carves the space into smaller and smaller rectangular regions,
letting you quickly rule out entire regions when searching.

## Structure (2D example)
- At depth 0 (root), split by X coordinate: left subtree = smaller X,
  right subtree = larger X.
- At depth 1, split by Y coordinate.
- At depth 2, split by X coordinate again.
- ...alternates with `axis = depth % k` (k = number of dimensions).

```
Points: (3,6), (17,15), (13,15), (6,12), (9,1), (2,7), (10,19)

              (3,6)  [split by X]
             /       \
      (2,7)[Y]     (17,15)[Y]
                    /        \
             (13,15)[X]   (10,19)[X]  ...etc
```

## Core Operations
1. **Build/Insert** — descend comparing only the current depth's axis,
   like a BST but with a rotating comparison key.
2. **Nearest Neighbor Search** — descend like a normal search, but on the
   way back UP, check if the "other side" of each split could possibly
   contain a closer point (using the split-axis distance as a bound) —
   this pruning is what avoids checking every single point.
3. **Range Search** — find all points inside a bounding box, pruning
   subtrees whose entire region falls outside the box.

## Time Complexity (for a roughly balanced K-D Tree)
| Operation | Average | Worst Case |
|-----------|-----------|---------------|
| Build (n points) | O(n log n) | O(n log n) |
| Insert     | O(log n)  | O(n) (if tree becomes unbalanced) |
| Nearest Neighbor Search | O(log n) | O(n) |
| Range Search | O(√n + m), m = points found | O(n) |

Note: unlike AVL/Red-Black, a basic K-D Tree does NOT self-balance on
insert — building it from a pre-sorted/median-chosen point set upfront
gives the best guarantees. This file demonstrates the STRUCTURE and core
query logic, not a self-balancing variant.

## Space Complexity
O(n)

## Where it's used
- Nearest-neighbor search (recommendation systems, k-NN machine learning).
- Computer graphics (ray tracing, collision detection).
- Robotics and pathfinding (spatial obstacle queries).
- GIS / mapping systems (finding nearby locations).

## When to use
You're working with MULTI-DIMENSIONAL data (points in 2D/3D/etc.) and need
efficient nearest-neighbor or range queries — a plain BST or Hash Map has
no concept of "spatial closeness" across multiple dimensions at once.


## C++ Implementation

```cpp
// =============================================================
// K-D TREE (2D version) - insert + nearest neighbor search
// Alternates splitting on X and Y at each depth level.
// =============================================================
#include <iostream>
#include <cmath>
#include <climits>
using namespace std;

struct Point {
    int x, y;
};

struct KDNode {
    Point point;
    KDNode* left;
    KDNode* right;

    KDNode(Point p) {
        point = p;
        left = nullptr;
        right = nullptr;
    }
};

class KDTree {
public:
    KDNode* root;
    KDTree() { root = nullptr; }

    // depth determines which axis we split on: even depth = X, odd depth = Y.
    // This alternation is THE defining feature of a K-D Tree vs a plain BST.
    KDNode* insert(KDNode* node, Point point, int depth) {
        if (node == nullptr) {
            return new KDNode(point);
        }

        int axis = depth % 2; // 0 = compare X, 1 = compare Y

        bool goLeft;
        if (axis == 0) {
            goLeft = point.x < node->point.x;
        } else {
            goLeft = point.y < node->point.y;
        }

        if (goLeft) {
            node->left = insert(node->left, point, depth + 1);
        } else {
            node->right = insert(node->right, point, depth + 1);
        }

        return node;
    }

    void insert(Point point) {
        root = insert(root, point, 0);
    }

    double distance(Point a, Point b) {
        return sqrt(pow(a.x - b.x, 2) + pow(a.y - b.y, 2));
    }

    // Recursively find the closest point to `target`.
    // Key idea: after checking the "obvious" side (based on the split axis),
    // we ALSO check the other side IF it's possible a closer point could
    // exist there - i.e. if the distance to the splitting line itself is
    // less than our current best distance. This pruning is what makes
    // K-D Tree search much faster than checking every point (O(n)).
    void nearestNeighbor(KDNode* node, Point target, int depth, KDNode*& best, double& bestDist) {
        if (node == nullptr) return;

        double d = distance(node->point, target);
        if (d < bestDist) {
            bestDist = d;
            best = node;
        }

        int axis = depth % 2;
        int diff = (axis == 0) ? (target.x - node->point.x) : (target.y - node->point.y);

        // decide which side to search first (the side target actually falls on)
        KDNode* nearSide = (diff < 0) ? node->left : node->right;
        KDNode* farSide = (diff < 0) ? node->right : node->left;

        nearestNeighbor(nearSide, target, depth + 1, best, bestDist);

        // only explore the far side if the splitting plane itself is
        // closer than our current best - otherwise it's impossible for
        // anything over there to beat our current best distance
        if (abs(diff) < bestDist) {
            nearestNeighbor(farSide, target, depth + 1, best, bestDist);
        }
    }

    Point findNearest(Point target) {
        KDNode* best = nullptr;
        double bestDist = 1e18;
        nearestNeighbor(root, target, 0, best, bestDist);
        return best->point;
    }
};

int main() {
    KDTree tree;

    Point points[] = {{3,6}, {17,15}, {13,15}, {6,12}, {9,1}, {2,7}, {10,19}};
    for (Point p : points) {
        tree.insert(p);
    }

    Point target = {9, 2};
    Point nearest = tree.findNearest(target);

    cout << "Target point: (" << target.x << ", " << target.y << ")\n";
    cout << "Nearest point found: (" << nearest.x << ", " << nearest.y << ")\n";
    // (9,1) is closest to (9,2) among the inserted points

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
