# Pancake Sort in C++

## Definition & Identification
- **Definition:** Sorts a sequence by repeatedly finding the maximum element in the unsorted prefix and moving it to its target position using only prefix reversals (flips).
- **Pehchan (When to use):** When the only allowed modification operation is reversing a prefix (like flipping pancakes). Useful in permutation networks, constrained hardware architectures, and algorithmic puzzles.

---

## Array Implementation

**Question:** How would you implement or utilize `Pancake Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <iterator>

using namespace std;

// Pancake Sort implementation on std::vector using C++ STL algorithms
void pancake_sort_array(vector<int>& arr) {
    int n = arr.size();
    for (int curr_size = n; curr_size > 1; --curr_size) {
        // Find iterator to maximum element in unsorted range arr[0 ... curr_size - 1] using std::max_element
        auto max_it = max_element(arr.begin(), arr.begin() + curr_size);
        int max_idx = distance(arr.begin(), max_it);

        if (max_idx != curr_size - 1) {
            // 1) Flip max element to front using std::reverse if not already at index 0
            if (max_idx > 0) {
                reverse(arr.begin(), arr.begin() + max_idx + 1);
            }
            // 2) Flip current prefix to place max element at its correct position
            reverse(arr.begin(), arr.begin() + curr_size);
        }
    }
}

void run_Pancake_Sort_Array() {
    vector<int> data = {23, 10, 20, 11, 12, 6, 7};

    cout << "Original Array: ";
    for (int x : data) cout << x << " ";
    cout << "\n";

    pancake_sort_array(data);

    cout << "Sorted Array:   ";
    for (int x : data) cout << x << " ";
    cout << "\n";
}

int main() {
    run_Pancake_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Pancake Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>
#include <iterator>

using namespace std;

// Pancake Sort on std::list leveraging BidirectionalIterator with std::reverse and std::max_element
void pancake_sort_linked_list(list<int>& dataList) {
    int n = dataList.size();
    for (int curr_size = n; curr_size > 1; --curr_size) {
        auto curr_end = next(dataList.begin(), curr_size);
        // Find iterator to maximum element in the prefix [begin, curr_end)
        auto max_it = max_element(dataList.begin(), curr_end);

        // If max element is not already at the end of current prefix
        if (next(max_it) != curr_end) {
            // 1) Flip prefix up to max_it (inclusive) to move max element to front
            if (max_it != dataList.begin()) {
                reverse(dataList.begin(), next(max_it));
            }
            // 2) Flip entire prefix [begin, curr_end) to move max element to end of prefix
            reverse(dataList.begin(), curr_end);
        }
    }
}

void run_Pancake_Sort_LinkedList() {
    list<int> dataList = {23, 10, 20, 11, 12, 6, 7};

    cout << "Original Linked List: ";
    for (int x : dataList) cout << x << " -> ";
    cout << "nullptr\n";

    pancake_sort_linked_list(dataList);

    cout << "Sorted Linked List:   ";
    for (int x : dataList) cout << x << " -> ";
    cout << "nullptr\n";
}

int main() {
    run_Pancake_Sort_LinkedList();
    return 0;
}
```

## Tree Implementation

**Question:** Demonstrate `Pancake Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <memory>

using namespace std;

// Binary Tree Node definition
struct TreeNode {
    int val;
    unique_ptr<TreeNode> left;
    unique_ptr<TreeNode> right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

// Flatten Tree values into a vector via in-order traversal
void extract_tree_values(const TreeNode* root, vector<int>& values) {
    if (!root) return;
    extract_tree_values(root->left.get(), values);
    values.push_back(root->val);
    extract_tree_values(root->right.get(), values);
}

// Reconstruct a balanced Binary Search Tree from a sorted vector
unique_ptr<TreeNode> build_balanced_bst(const vector<int>& sorted_vals, int start, int end) {
    if (start > end) return nullptr;
    int mid = start + (end - start) / 2;
    auto node = make_unique<TreeNode>(sorted_vals[mid]);
    node->left = build_balanced_bst(sorted_vals, start, mid - 1);
    node->right = build_balanced_bst(sorted_vals, mid + 1, end);
    return node;
}

// Pancake Sort applied to tree nodes to produce a sorted balanced BST
unique_ptr<TreeNode> pancake_sort_tree(const unique_ptr<TreeNode>& root) {
    if (!root) return nullptr;

    // 1) Extract all node values
    vector<int> values;
    extract_tree_values(root.get(), values);

    // 2) Apply Pancake Sort on collected vector values using STL algorithms
    int n = values.size();
    for (int curr_size = n; curr_size > 1; --curr_size) {
        auto max_it = max_element(values.begin(), values.begin() + curr_size);
        int max_idx = distance(values.begin(), max_it);

        if (max_idx != curr_size - 1) {
            if (max_idx > 0) {
                reverse(values.begin(), values.begin() + max_idx + 1);
            }
            reverse(values.begin(), values.begin() + curr_size);
        }
    }

    // 3) Rebuild balanced BST from sorted values
    return build_balanced_bst(values, 0, n - 1);
}

// In-order traversal print helper
void inorder_traversal(const TreeNode* root) {
    if (!root) return;
    inorder_traversal(root->left.get());
    cout << root->val << " ";
    inorder_traversal(root->right.get());
}

void run_Pancake_Sort_Tree() {
    auto root = make_unique<TreeNode>(23);
    root->left = make_unique<TreeNode>(10);
    root->right = make_unique<TreeNode>(20);
    root->left->left = make_unique<TreeNode>(11);
    root->left->right = make_unique<TreeNode>(12);
    root->right->left = make_unique<TreeNode>(6);
    root->right->right = make_unique<TreeNode>(7);

    cout << "Original Tree (In-order):       ";
    inorder_traversal(root.get());
    cout << "\n";

    auto sorted_root = pancake_sort_tree(root);

    cout << "Sorted Balanced BST (In-order): ";
    inorder_traversal(sorted_root.get());
    cout << "\n";
}

int main() {
    run_Pancake_Sort_Tree();
    return 0;
}
```

## Complexity & Characteristics
- **Time Complexity:**
  - **Best Case:** $O(N^2)$ comparisons (or $O(N)$ with sortedness verification).
  - **Average Case:** $O(N^2)$ comparisons with at most $2N - 3$ prefix reversals ($O(N^2)$ total work).
  - **Worst Case:** $O(N^2)$ comparisons with at most $2N - 3$ prefix reversals.
- **Space Complexity:**
  - **Array / Linked List:** $O(1)$ auxiliary space (in-place prefix reversals).
  - **Tree:** $O(N)$ auxiliary space for flattened vector and recursion stack.
- **Key Advantage:** Leverages C++ STL algorithms (`std::max_element`, `std::reverse`, `std::distance`, `std::next`) and containers (`std::vector`, `std::list`, `std::unique_ptr`) to implement concise and idiomatically modern C++ code.
