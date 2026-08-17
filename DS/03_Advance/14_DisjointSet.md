# Disjoint Set / Union-Find (DSU)

## What it is
A data structure that tracks a collection of elements split into
**non-overlapping (disjoint) groups/sets**, and efficiently answers:
1. "Which group does element X belong to?" → `find(x)`
2. "Merge the groups containing X and Y." → `union(x, y)`

## Real world analogy
Friend circles at a party. `find(person)` tells you which friend circle
they belong to. `union(A, B)` merges two friend circles when you introduce
a mutual friend connecting them.

## Structure
Each set is represented as a tree, where every node points to a `parent`.
The **root** of that tree is the "representative" of the whole set —
two elements are in the same set if and only if they share the same root.

## Two Key Optimizations (without these, it's slow)
1. **Path Compression** — during `find(x)`, make every node on the path
   point DIRECTLY to the root, flattening the tree for future calls.
2. **Union by Rank/Size** — when merging two sets, always attach the
   SMALLER tree under the root of the LARGER tree, preventing trees
   from becoming tall/skewed.

With BOTH optimizations combined, operations become nearly O(1) —
technically O(α(n)), where α is the inverse Ackermann function, which
grows so slowly it's effectively constant for any realistic input size.

## Time Complexity
| Operation | Without optimization | With Path Compression + Union by Rank |
|-----------|-------------------------|------------------------------------------|
| find        | O(n) worst case        | O(α(n)) ≈ O(1) amortized                |
| union        | O(n) worst case       | O(α(n)) ≈ O(1) amortized                |

## Space Complexity
O(n)

## Where it's used
- **Kruskal's Algorithm** for Minimum Spanning Tree (check if adding an
  edge creates a cycle).
- Detecting cycles in an undirected graph.
- Network connectivity problems.
- Image processing (connected components).
- "Number of provinces/friend circles" style problems.

## When to use
Whenever you need to repeatedly group elements together and query group
membership, especially in graph problems involving connectivity.


## C++ Implementation

```cpp
// =============================================================
// DISJOINT SET (UNION-FIND) - with Path Compression + Union by Rank
// =============================================================
#include <iostream>
#include <vector>
using namespace std;

class DisjointSet {
private:
    vector<int> parent; // parent[i] = parent of i (or i itself if it's a root)
    vector<int> rank_;   // rank[i] = approximate height of tree rooted at i

public:
    DisjointSet(int n) {
        parent.resize(n);
        rank_.resize(n, 0);
        for (int i = 0; i < n; i++) {
            parent[i] = i; // initially, every element is its own parent (own set)
        }
    }

    // Find the representative (root) of the set containing x.
    // Uses PATH COMPRESSION: every node visited on the way gets
    // re-pointed directly to the root, so future find() calls are faster.
    int find(int x) {
        if (parent[x] != x) {
            parent[x] = find(parent[x]); // recurse to root, then compress path
        }
        return parent[x];
    }

    // Merge the sets containing x and y.
    // Uses UNION BY RANK: attach the smaller tree under the bigger one's
    // root, to avoid creating tall skewed trees.
    void unionSets(int x, int y) {
        int rootX = find(x);
        int rootY = find(y);

        if (rootX == rootY) return; // already in the same set, nothing to do

        if (rank_[rootX] < rank_[rootY]) {
            parent[rootX] = rootY; // attach smaller-ranked tree under bigger one
        } else if (rank_[rootX] > rank_[rootY]) {
            parent[rootY] = rootX;
        } else {
            // equal rank: pick one as parent, increase its rank by 1
            parent[rootY] = rootX;
            rank_[rootX]++;
        }
    }

    bool connected(int x, int y) {
        return find(x) == find(y);
    }
};

int main() {
    // 6 elements, initially each in its own set: {0} {1} {2} {3} {4} {5}
    DisjointSet ds(6);

    ds.unionSets(0, 1); // {0,1} {2} {3} {4} {5}
    ds.unionSets(2, 3); // {0,1} {2,3} {4} {5}
    ds.unionSets(1, 2); // {0,1,2,3} {4} {5}  -- merges the two groups

    cout << "connected(0, 3): " << (ds.connected(0, 3) ? "true" : "false") << "\n"; // true, same group now
    cout << "connected(0, 4): " << (ds.connected(0, 4) ? "true" : "false") << "\n"; // false, different groups

    ds.unionSets(4, 5); // {0,1,2,3} {4,5}
    cout << "connected(4, 5): " << (ds.connected(4, 5) ? "true" : "false") << "\n"; // true

    cout << "connected(3, 5): " << (ds.connected(3, 5) ? "true" : "false") << "\n"; // false, still separate groups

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
