# Bubble Sort in C++

## Definition & Identification
- **Definition:** Repeatedly compares and swaps adjacent elements if they are in the wrong order until the entire container is sorted.
- **Pehchan (When to use):** Teaching purposes; detecting if a container is already sorted (can stop early in $O(N)$ time); small dataset in-place sorting.

---

## Array Implementation

**Question:** How would you implement or utilize `Bubble Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <utility>

using namespace std;

// Generic Bubble Sort implementation using STL RandomAccessIterators and std::swap
template <typename RandomIt>
void bubble_sort(RandomIt first, RandomIt last) {
    if (first == last) return;
    bool swapped = true;
    while (swapped) {
        swapped = false;
        for (auto it = first; it != last - 1; ++it) {
            if (*(it + 1) < *it) {
                std::swap(*it, *(it + 1));
                swapped = true;
            }
        }
        --last; // The largest unsorted element is now at the end
    }
}

void run_Bubble_Sort_Array() {
    vector<int> data = {64, 34, 25, 12, 22, 11, 90};

    cout << "Original Array: ";
    for (int num : data) cout << num << " ";
    cout << endl;

    // Sort using custom STL-iterator based Bubble Sort
    bubble_sort(data.begin(), data.end());

    cout << "Sorted Array:   ";
    for (int num : data) cout << num << " ";
    cout << endl;
}

int main() {
    run_Bubble_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Bubble Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>
#include <iterator>
#include <utility>

using namespace std;

// Bubble sort on std::list using bidirectional iterators and std::swap
void bubble_sort_list(list<int>& lst) {
    if (lst.empty()) return;

    bool swapped = true;
    auto end_it = lst.end();

    while (swapped) {
        swapped = false;
        auto current = lst.begin();
        auto next_it = std::next(current);

        while (next_it != end_it) {
            if (*current > *next_it) {
                std::swap(*current, *next_it);
                swapped = true;
            }
            ++current;
            ++next_it;
        }
        end_it = current; // Shrink the unsorted boundary
    }
}

void run_Bubble_Sort_LinkedList() {
    list<int> dataList = {64, 34, 25, 12, 22, 11, 90};

    cout << "Original Linked List: ";
    for (int num : dataList) cout << num << " ";
    cout << endl;

    // Adapt Bubble Sort to STL std::list
    bubble_sort_list(dataList);

    cout << "Sorted Linked List:   ";
    for (int num : dataList) cout << num << " ";
    cout << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Bubble Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <memory>
#include <utility>

using namespace std;

struct TreeNode {
    int val;
    unique_ptr<TreeNode> left;
    unique_ptr<TreeNode> right;
    explicit TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
};

// In-order traversal to extract tree values
void store_inorder(const TreeNode* root, vector<int>& vals) {
    if (!root) return;
    store_inorder(root->left.get(), vals);
    vals.push_back(root->val);
    store_inorder(root->right.get(), vals);
}

// In-order traversal to write back sorted values
void restore_inorder(TreeNode* root, const vector<int>& vals, size_t& index) {
    if (!root) return;
    restore_inorder(root->left.get(), vals, index);
    root->val = vals[index++];
    restore_inorder(root->right.get(), vals, index);
}

// Generic Bubble Sort using STL iterators and std::swap
template <typename RandomIt>
void bubble_sort(RandomIt first, RandomIt last) {
    if (first == last) return;
    bool swapped = true;
    while (swapped) {
        swapped = false;
        for (auto it = first; it != last - 1; ++it) {
            if (*(it + 1) < *it) {
                std::swap(*it, *(it + 1));
                swapped = true;
            }
        }
        --last;
    }
}

// Sorts binary tree values in-order using Bubble Sort
void bubble_sort_tree(TreeNode* root) {
    if (!root) return;
    vector<int> vals;
    store_inorder(root, vals);

    bubble_sort(vals.begin(), vals.end());

    size_t index = 0;
    restore_inorder(root, vals, index);
}

void print_tree_inorder(const TreeNode* root) {
    if (!root) return;
    print_tree_inorder(root->left.get());
    cout << root->val << " ";
    print_tree_inorder(root->right.get());
}

void run_Bubble_Sort_Tree() {
    // Unsorted Binary Tree:
    //        30
    //       /  \
    //     50    10
    //    /  \
    //   40   20
    auto root = make_unique<TreeNode>(30);
    root->left = make_unique<TreeNode>(50);
    root->right = make_unique<TreeNode>(10);
    root->left->left = make_unique<TreeNode>(40);
    root->left->right = make_unique<TreeNode>(20);

    cout << "Original Tree (In-order): ";
    print_tree_inorder(root.get());
    cout << endl;

    bubble_sort_tree(root.get());

    cout << "Sorted Tree (In-order):   ";
    print_tree_inorder(root.get());
    cout << endl;
}
```
