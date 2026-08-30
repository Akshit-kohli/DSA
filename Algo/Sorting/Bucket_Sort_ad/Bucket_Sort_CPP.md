# Bucket Sort in C++

## Definition & Identification
- **Definition:** Distributes elements into a set of buckets, sorts each bucket individually (using STL algorithms or container member sort), and concatenates the buckets to form the final sorted sequence.
- **Pehchan (When to use):** Elements are uniformly distributed over a known range (e.g., floating-point decimals in `[0.0, 1.0)` or bounded keys); delivers $O(N)$ linear average time complexity.

---

## Array Implementation

**Question:** How would you implement or utilize `Bucket Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

// Bucket Sort implementation on std::vector using STL algorithms
void bucket_sort_array(vector<float>& arr) {
    int n = arr.size();
    if (n <= 1) return;

    // 1) Find minimum and maximum elements using STL
    float min_val = *min_element(arr.begin(), arr.end());
    float max_val = *max_element(arr.begin(), arr.end());
    float range = max_val - min_val;

    if (range == 0.0f) return; // All elements identical

    // 2) Create n empty buckets using std::vector<vector<float>>
    vector<vector<float>> buckets(n);

    // 3) Distribute elements into buckets based on range
    for (float val : arr) {
        int bucket_idx = static_cast<int>(((val - min_val) / range) * (n - 1));
        buckets[bucket_idx].push_back(val);
    }

    // 4) Sort individual buckets using STL std::sort
    for (int i = 0; i < n; i++) {
        sort(buckets[i].begin(), buckets[i].end());
    }

    // 5) Concatenate all buckets back into the original vector
    int index = 0;
    for (int i = 0; i < n; i++) {
        for (float val : buckets[i]) {
            arr[index++] = val;
        }
    }
}

void run_Bucket_Sort_Array() {
    vector<float> data = {0.897f, 0.565f, 0.656f, 0.1234f, 0.665f, 0.3434f, 0.4321f};

    cout << "Original Array: ";
    for (float x : data) cout << x << " ";
    cout << "\n";

    bucket_sort_array(data);

    cout << "Sorted Array:   ";
    for (float x : data) cout << x << " ";
    cout << "\n";
}

int main() {
    run_Bucket_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Bucket Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <vector>
#include <algorithm>

using namespace std;

// Bucket Sort implementation using STL std::list and member sort / splice
void bucket_sort_linked_list(list<float>& dataList, int num_buckets = 5) {
    if (dataList.size() <= 1) return;

    // 1) Find min and max values
    float min_val = *min_element(dataList.begin(), dataList.end());
    float max_val = *max_element(dataList.begin(), dataList.end());
    float range = max_val - min_val;

    if (range == 0.0f) return;

    // 2) Create buckets of std::list
    vector<list<float>> buckets(num_buckets);

    // 3) Distribute elements into list buckets
    for (float val : dataList) {
        int idx = static_cast<int>(((val - min_val) / range) * (num_buckets - 1));
        buckets[idx].push_back(val);
    }

    // 4) Sort each bucket using std::list::sort and splice back into original list
    dataList.clear();
    for (auto& bucket : buckets) {
        bucket.sort(); // STL member sort for std::list
        dataList.splice(dataList.end(), bucket); // O(1) node transfer
    }
}

void run_Bucket_Sort_LinkedList() {
    list<float> dataList = {0.78f, 0.17f, 0.39f, 0.26f, 0.72f, 0.94f, 0.21f, 0.12f, 0.23f, 0.68f};

    cout << "Original Linked List: ";
    for (float x : dataList) cout << x << " -> ";
    cout << "nullptr\n";

    bucket_sort_linked_list(dataList, 5);

    cout << "Sorted Linked List:   ";
    for (float x : dataList) cout << x << " -> ";
    cout << "nullptr\n";
}

int main() {
    run_Bucket_Sort_LinkedList();
    return 0;
}
```

## Tree Implementation

**Question:** Demonstrate `Bucket Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <memory>

using namespace std;

// Binary Tree Node definition
struct TreeNode {
    float val;
    unique_ptr<TreeNode> left;
    unique_ptr<TreeNode> right;
    TreeNode(float v) : val(v), left(nullptr), right(nullptr) {}
};

// Flatten Tree values into a vector via in-order traversal
void extract_tree_values(const TreeNode* root, vector<float>& values) {
    if (!root) return;
    extract_tree_values(root->left.get(), values);
    values.push_back(root->val);
    extract_tree_values(root->right.get(), values);
}

// Reconstruct a balanced Binary Search Tree from a sorted vector
unique_ptr<TreeNode> build_balanced_bst(const vector<float>& sorted_vals, int start, int end) {
    if (start > end) return nullptr;
    int mid = start + (end - start) / 2;
    auto node = make_unique<TreeNode>(sorted_vals[mid]);
    node->left = build_balanced_bst(sorted_vals, start, mid - 1);
    node->right = build_balanced_bst(sorted_vals, mid + 1, end);
    return node;
}

// Bucket Sort applied to tree nodes to produce a sorted balanced BST
unique_ptr<TreeNode> bucket_sort_tree(const unique_ptr<TreeNode>& root) {
    if (!root) return nullptr;

    // 1) Extract all node values
    vector<float> values;
    extract_tree_values(root.get(), values);

    int n = values.size();
    if (n <= 1) {
        return build_balanced_bst(values, 0, n - 1);
    }

    // 2) Apply Bucket Sort on the collected values
    float min_val = *min_element(values.begin(), values.end());
    float max_val = *max_element(values.begin(), values.end());
    float range = max_val - min_val;

    vector<vector<float>> buckets(n);
    for (float val : values) {
        int idx = (range == 0) ? 0 : static_cast<int>(((val - min_val) / range) * (n - 1));
        buckets[idx].push_back(val);
    }

    vector<float> sorted_vals;
    sorted_vals.reserve(n);
    for (auto& bucket : buckets) {
        sort(bucket.begin(), bucket.end()); // STL sort
        for (float val : bucket) {
            sorted_vals.push_back(val);
        }
    }

    // 3) Rebuild balanced BST
    return build_balanced_bst(sorted_vals, 0, n - 1);
}

// In-order traversal print helper
void inorder_traversal(const TreeNode* root) {
    if (!root) return;
    inorder_traversal(root->left.get());
    cout << root->val << " ";
    inorder_traversal(root->right.get());
}

void run_Bucket_Sort_Tree() {
    // Construct an unsorted binary tree
    auto root = make_unique<TreeNode>(0.45f);
    root->left = make_unique<TreeNode>(0.89f);
    root->right = make_unique<TreeNode>(0.12f);
    root->left->left = make_unique<TreeNode>(0.67f);
    root->right->left = make_unique<TreeNode>(0.34f);

    cout << "Original Tree (In-order):       ";
    inorder_traversal(root.get());
    cout << "\n";

    auto sorted_root = bucket_sort_tree(root);

    cout << "Sorted Balanced BST (In-order): ";
    inorder_traversal(sorted_root.get());
    cout << "\n";
}

int main() {
    run_Bucket_Sort_Tree();
    return 0;
}
```

## Complexity & Characteristics
- **Time Complexity:**
  - **Best Case:** $O(N + K)$ — Even distribution across $K$ buckets.
  - **Average Case:** $O(N + K)$ (linear $O(N)$ when $K \approx N$).
  - **Worst Case:** $O(N \log N)$ (when using `std::sort` on skewed buckets) or $O(N^2)$.
- **Space Complexity:** $O(N + K)$ auxiliary space for dynamic bucket allocation.
- **Key Advantage:** Leverages C++ STL containers (`std::vector`, `std::list`, `std::unique_ptr`) and algorithms (`std::sort`, `std::min_element`, `std::max_element`) for concise, safe, and performant sorting.
