# Heap Sort in C++

## Definition & Identification
- **Definition:** Builds a max-heap/min-heap and extracts the top element repeatedly to sort the collection.
- **Pehchan (When to use):** $O(N \log N)$ guaranteed time; in-place; when stability is not required.

---

## Array Implementation

**Question:** How would you implement or utilize `Heap Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void printVector(const vector<int>& arr) {
    for (int x : arr) {
        cout << x << " ";
    }
    cout << "\n";
}

void run_Heap_Sort_Array() {
    vector<int> data = {4, 2, 9, 1, 5, 8, 3, 7, 6};
    
    cout << "Original Array: ";
    printVector(data);

    // 1. Rearrange elements into a max-heap using std::make_heap - O(N)
    make_heap(data.begin(), data.end());
    cout << "After make_heap (Max-Heap structure): ";
    printVector(data);

    // 2. Sort the heap elements in ascending order using std::sort_heap - O(N log N)
    sort_heap(data.begin(), data.end());
    cout << "Sorted Array after sort_heap: ";
    printVector(data);
}

int main() {
    run_Heap_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Heap Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <vector>
#include <algorithm>

using namespace std;

void run_Heap_Sort_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5, 8, 3, 7, 6};
    
    cout << "Original Linked List: ";
    for (int val : dataList) cout << val << " ";
    cout << "\n";

    // Transfer list elements to vector for random-access heap algorithms
    vector<int> temp(dataList.begin(), dataList.end());

    // Build max-heap and sort using std::make_heap and std::sort_heap
    make_heap(temp.begin(), temp.end());
    sort_heap(temp.begin(), temp.end());

    // Reassign sorted elements back into the linked list
    dataList.assign(temp.begin(), temp.end());

    cout << "Sorted Linked List using Heap Sort: ";
    for (int val : dataList) cout << val << " ";
    cout << "\n";
}
```

## Tree Implementation

**Question:** Demonstrate `Heap Sort` operating on a Tree structure using C++.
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

// Helper function to extract tree elements
void extractElements(TreeNode* root, vector<int>& elements) {
    if (!root) return;
    elements.push_back(root->val);
    extractElements(root->left, elements);
    extractElements(root->right, elements);
}

void run_Heap_Sort_Tree() {
    // Construct sample Binary Tree
    TreeNode* root = new TreeNode(4);
    root->left = new TreeNode(2);
    root->right = new TreeNode(9);
    root->left->left = new TreeNode(1);
    root->left->right = new TreeNode(5);

    vector<int> elements;
    extractElements(root, elements);

    cout << "Tree elements extracted: ";
    for (int val : elements) cout << val << " ";
    cout << "\n";

    // Heap Sort using std::make_heap and std::sort_heap
    make_heap(elements.begin(), elements.end());
    sort_heap(elements.begin(), elements.end());

    cout << "Sorted Tree elements using Heap Sort: ";
    for (int val : elements) cout << val << " ";
    cout << "\n";
}
```

## Complexity & Characteristics
- **Time Complexity:**
  - Best Case: $O(N \log N)$
  - Average Case: $O(N \log N)$
  - Worst Case: $O(N \log N)$
- **Space Complexity:** $O(1)$ auxiliary space for arrays (in-place with STL heap algorithms on `std::vector`)
- **Stability:** Not stable

