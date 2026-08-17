# C++ Implementation: Fenwick Tree (Binary Indexed Tree)

## Is there a built-in STL?
**No.** There is no built-in Fenwick Tree in C++.

## How do we use C++ STL to build it?
A Fenwick Tree is conceptually a tree, but it is implemented using a **single 1-indexed `std::vector`**. 
The magic of a Fenwick Tree relies purely on bitwise operations applied to the vector's indices.

## Behind the Scenes (Bitwise Magic)
To navigate the tree (to find the parent or the next node to update), we use the two's complement bitwise trick to isolate the lowest set bit:
`idx & (-idx)`

By adding or subtracting this value from our current index in the `std::vector`, we can traverse the imaginary tree structure in $O(\log N)$ time, making it much easier to code and slightly faster in practice than a Segment Tree (though slightly less versatile).

## Standard C++ Blueprint
```cpp
#include <vector>

class FenwickTree {
    std::vector<int> bit; // 1-indexed array
    int n;

public:
    FenwickTree(int size) {
        n = size;
        bit.assign(n + 1, 0); // Size N+1 because it's 1-indexed
    }

    // Add 'val' to index 'i'
    void update(int i, int val) {
        // i must be 1-indexed!
        for (; i <= n; i += (i & -i)) {
            bit[i] += val;
        }
    }

    // Get prefix sum from 1 to i
    int query(int i) {
        int sum = 0;
        for (; i > 0; i -= (i & -i)) {
            sum += bit[i];
        }
        return sum;
    }
};
```
