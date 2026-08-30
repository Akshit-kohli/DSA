# Counting Sort in C++

## Definition & Identification
- **Definition:** Non-comparison-based sorting algorithm that counts the frequency of each unique element within a given range to place elements in sorted order.
- **Pehchan (When to use):** Discrete integer keys within a known and reasonably small range ($K = \max - \min + 1 = O(N)$); achieves linear $O(N + K)$ time.

---

## Array Implementation

**Question:** How would you implement or utilize `Counting Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <numeric>

using namespace std;

// Stable Counting Sort using STL containers and algorithms
void counting_sort_array(vector<int>& arr) {
    if (arr.empty()) return;

    // Step 1: Find min and max using STL std::minmax_element
    auto [min_it, max_it] = minmax_element(arr.begin(), arr.end());
    int min_val = *min_it;
    int max_val = *max_it;
    int range = max_val - min_val + 1;

    // Step 2: Frequency array initialized to 0
    vector<int> count(range, 0);
    for (int num : arr) {
        count[num - min_val]++;
    }

    // Step 3: Prefix sums for stable positioning
    for (int i = 1; i < range; ++i) {
        count[i] += count[i - 1];
    }

    // Step 4: Build output vector iterating backwards for stability
    vector<int> output(arr.size());
    for (int i = static_cast<int>(arr.size()) - 1; i >= 0; --i) {
        output[count[arr[i] - min_val] - 1] = arr[i];
        count[arr[i] - min_val]--;
    }

    arr = std::move(output);
}

void run_Counting_Sort_Array() {
    vector<int> data = {4, 2, -2, 9, 1, 5, 2, -2};
    cout << "Original Array: ";
    for (int x : data) cout << x << " ";
    cout << "\n";

    counting_sort_array(data);

    cout << "Sorted Array:   ";
    for (int x : data) cout << x << " ";
    cout << "\n";
}

int main() {
    run_Counting_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Counting Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <vector>
#include <algorithm>

using namespace std;

// Counting Sort adapted for std::list
void counting_sort_linked_list(list<int>& lst) {
    if (lst.empty()) return;

    // Step 1: Find min and max values in the list
    auto [min_it, max_it] = minmax_element(lst.begin(), lst.end());
    int min_val = *min_it;
    int max_val = *max_it;
    int range = max_val - min_val + 1;

    // Step 2: Build frequency counts
    vector<int> count(range, 0);
    for (int val : lst) {
        count[val - min_val]++;
    }

    // Step 3: Overwrite linked list elements in-place in sorted order
    auto it = lst.begin();
    for (int i = 0; i < range; ++i) {
        while (count[i] > 0) {
            *it = i + min_val;
            ++it;
            --count[i];
        }
    }
}

void run_Counting_Sort_LinkedList() {
    list<int> dataList = {4, 2, -2, 9, 1, 5, 2};
    cout << "Original List: ";
    for (int x : dataList) cout << x << " ";
    cout << "\n";

    counting_sort_linked_list(dataList);

    cout << "Sorted List:   ";
    for (int x : dataList) cout << x << " ";
    cout << "\n";
}
```

## Tree Implementation

**Question:** Demonstrate `Counting Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
};

// Helper to collect all node values from the tree
void collect_tree_values(TreeNode* root, vector<int>& values) {
    if (!root) return;
    values.push_back(root->val);
    collect_tree_values(root->left, values);
    collect_tree_values(root->right, values);
}

// Helper to write sorted values back into the tree in-order (making it a BST)
void inorder_write_tree(TreeNode* root, const vector<int>& sorted_values, size_t& idx) {
    if (!root) return;
    inorder_write_tree(root->left, sorted_values, idx);
    root->val = sorted_values[idx++];
    inorder_write_tree(root->right, sorted_values, idx);
}

// Counting Sort on Tree: sorts tree node values to satisfy the BST property
void counting_sort_tree(TreeNode* root) {
    if (!root) return;

    // Step 1: Collect all values
    vector<int> values;
    collect_tree_values(root, values);

    // Step 2: Compute range and frequency counts using STL
    auto [min_it, max_it] = minmax_element(values.begin(), values.end());
    int min_val = *min_it;
    int max_val = *max_it;
    int range = max_val - min_val + 1;

    vector<int> count(range, 0);
    for (int v : values) {
        count[v - min_val]++;
    }

    // Step 3: Reconstruct sorted values vector
    vector<int> sorted_values;
    sorted_values.reserve(values.size());
    for (int i = 0; i < range; ++i) {
        while (count[i] > 0) {
            sorted_values.push_back(i + min_val);
            --count[i];
        }
    }

    // Step 4: Write sorted values back in-order
    size_t idx = 0;
    inorder_write_tree(root, sorted_values, idx);
}

void print_tree_inorder(TreeNode* root) {
    if (!root) return;
    print_tree_inorder(root->left);
    cout << root->val << " ";
    print_tree_inorder(root->right);
}

void free_tree(TreeNode* root) {
    if (!root) return;
    free_tree(root->left);
    free_tree(root->right);
    delete root;
}

void run_Counting_Sort_Tree() {
    TreeNode* root = new TreeNode(4);
    root->left = new TreeNode(9);
    root->right = new TreeNode(2);
    root->left->left = new TreeNode(1);
    root->left->right = new TreeNode(5);

    cout << "Original Tree (In-order): ";
    print_tree_inorder(root);
    cout << "\n";

    counting_sort_tree(root);

    cout << "Sorted Tree (In-order BST): ";
    print_tree_inorder(root);
    cout << "\n";

    free_tree(root);
}
```

