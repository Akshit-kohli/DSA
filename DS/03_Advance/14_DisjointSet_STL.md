# C++ Implementation: Disjoint Set (Union-Find)

## Is there a built-in STL?
**No.** There is no `std::disjoint_set` or `std::union_find` in C++. 

## How do we use C++ STL to build it?
In competitive programming and real-world C++, a Disjoint Set is almost exclusively implemented using **`std::vector`**.

You need two vectors:
1. `std::vector<int> parent;` (To keep track of the leader of the set)
2. `std::vector<int> rank;` (Or `size`, to keep the tree shallow when merging)

## Behind the Scenes (Why vector?)
Because the elements are numbered $0$ to $N-1$, we can use the element number directly as an index into the `parent` vector. This gives $O(1)$ memory access.
When you call `.push_back()` or initialize the vector to size $N$, it reserves a contiguous chunk of memory. Traversal is incredibly fast due to CPU caching.

## Standard C++ Template for Disjoint Set
```cpp
#include <iostream>
#include <vector>
#include <numeric> // for std::iota

class DisjointSet {
    std::vector<int> parent, rank;
public:
    DisjointSet(int n) {
        parent.resize(n);
        rank.assign(n, 0); // Initialize rank with 0
        
        // std::iota fills the vector with 0, 1, 2, 3... n-1
        std::iota(parent.begin(), parent.end(), 0);
    }

    int find(int i) {
        // Path Compression
        if (parent[i] == i)
            return i;
        return parent[i] = find(parent[i]); 
    }

    void unite(int i, int j) {
        int rootI = find(i);
        int rootJ = find(j);

        if (rootI != rootJ) {
            // Union by Rank
            if (rank[rootI] < rank[rootJ]) {
                parent[rootI] = rootJ;
            } else if (rank[rootI] > rank[rootJ]) {
                parent[rootJ] = rootI;
            } else {
                parent[rootJ] = rootI;
                rank[rootI]++;
            }
        }
    }
};

int main() {
    DisjointSet ds(5); // Elements 0 to 4
    ds.unite(0, 2);
    ds.unite(4, 2);
    // 0, 2, 4 are now in the same set!
    std::cout << "Are 0 and 4 connected? " << (ds.find(0) == ds.find(4)) << "\n";
    return 0;
}
```
