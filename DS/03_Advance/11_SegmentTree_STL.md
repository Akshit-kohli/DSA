# C++ Implementation: Segment Tree

## Is there a built-in STL?
**No.** There is no `std::segment_tree` in C++.

## How do we use C++ STL to build it?
A Segment Tree is a binary tree, but instead of creating a `struct Node` with left and right pointers (which is slow due to memory allocation overhead), we use a single **`std::vector`** to represent the tree as a flat array.

## Behind the Scenes (Why vector?)
Just like a Binary Heap, if a node is at index `i`:
- Its **left child** is at index `2 * i + 1`
- Its **right child** is at index `2 * i + 2`

Because we know the size of the array upfront, we pre-allocate the vector with `4 * N` size (the maximum possible size for a segment tree of `N` elements). Using a vector guarantees contiguous memory, making the recursive queries cache-friendly and extremely fast.

## Standard C++ Blueprint
```cpp
#include <vector>

class SegmentTree {
    std::vector<int> tree;
    int n;

public:
    SegmentTree(const std::vector<int>& arr) {
        n = arr.size();
        tree.assign(4 * n, 0); // Allocate 4*N space
        build(arr, 0, 0, n - 1);
    }

private:
    void build(const std::vector<int>& arr, int node, int start, int end) {
        if (start == end) {
            tree[node] = arr[start]; // Leaf node
            return;
        }
        
        int mid = start + (end - start) / 2;
        int leftChild = 2 * node + 1;
        int rightChild = 2 * node + 2;
        
        build(arr, leftChild, start, mid);
        build(arr, rightChild, mid + 1, end);
        
        // Merge step (e.g., Sum query)
        tree[node] = tree[leftChild] + tree[rightChild];
    }
};
```
