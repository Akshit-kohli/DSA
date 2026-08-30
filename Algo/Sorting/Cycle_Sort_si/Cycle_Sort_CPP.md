# Cycle Sort in C++

## Definition & Identification
- **Definition:** An in-place, unstable sorting algorithm based on permutation cycles that achieves the theoretical minimum number of memory writes.
- **Pehchan (When to use):** When memory writes are physically or computationally expensive (e.g., EEPROM, Flash memory, NVRAM wear leveling) and minimizing write cycles is critical.

---

## Array Implementation

**Question:** How would you implement or utilize `Cycle Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

// Custom Cycle Sort on std::vector using C++ STL algorithms (std::count_if, std::swap)
int cycleSort(vector<int>& arr) {
    int writes = 0;
    int n = arr.size();

    // Traverse array elements to locate and rotate cycles
    for (int cycle_start = 0; cycle_start <= n - 2; ++cycle_start) {
        int item = arr[cycle_start];

        // Find target position of 'item' using STL std::count_if
        int pos = cycle_start + count_if(arr.begin() + cycle_start + 1, arr.end(),
                                         [item](int val) { return val < item; });

        // If the element is already in the correct position, proceed to next cycle
        if (pos == cycle_start)
            continue;

        // Skip duplicate elements
        while (item == arr[pos])
            pos++;

        // Place item at its target position
        if (pos != cycle_start) {
            swap(item, arr[pos]);
            writes++;
        }

        // Rotate the rest of the cycle
        while (pos != cycle_start) {
            pos = cycle_start + count_if(arr.begin() + cycle_start + 1, arr.end(),
                                         [item](int val) { return val < item; });

            while (item == arr[pos])
                pos++;

            if (item != arr[pos]) {
                swap(item, arr[pos]);
                writes++;
            }
        }
    }
    return writes;
}

void run_Cycle_Sort_Array() {
    vector<int> data = {4, 2, 9, 1, 5, 2, 8, 3, 7, 6};
    
    cout << "Original Array: ";
    for (int x : data) cout << x << " ";
    cout << "\n";

    // 1. Custom Cycle Sort utilizing STL std::count_if and std::swap
    vector<int> customData = data;
    int writes = cycleSort(customData);
    cout << "Sorted Array (Custom Cycle Sort): ";
    for (int x : customData) cout << x << " ";
    cout << "\nTotal memory writes: " << writes << "\n";

    // 2. Standard C++ STL sort (IntroSort) for comparison
    vector<int> stlData = data;
    sort(stlData.begin(), stlData.end());
    cout << "Sorted Array (std::sort): ";
    for (int x : stlData) cout << x << " ";
    cout << "\n";
}

int main() {
    run_Cycle_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Cycle Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <vector>
#include <algorithm>

using namespace std;

int cycleSortVector(vector<int>& arr) {
    int writes = 0;
    int n = arr.size();
    for (int cycle_start = 0; cycle_start <= n - 2; ++cycle_start) {
        int item = arr[cycle_start];
        int pos = cycle_start + count_if(arr.begin() + cycle_start + 1, arr.end(),
                                         [item](int val) { return val < item; });

        if (pos == cycle_start) continue;

        while (item == arr[pos]) pos++;

        if (pos != cycle_start) {
            swap(item, arr[pos]);
            writes++;
        }

        while (pos != cycle_start) {
            pos = cycle_start + count_if(arr.begin() + cycle_start + 1, arr.end(),
                                         [item](int val) { return val < item; });

            while (item == arr[pos]) pos++;

            if (item != arr[pos]) {
                swap(item, arr[pos]);
                writes++;
            }
        }
    }
    return writes;
}

void run_Cycle_Sort_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5, 2, 8, 3, 7, 6};

    cout << "Original Linked List: ";
    for (int val : dataList) cout << val << " ";
    cout << "\n";

    // Transfer list elements to vector for indexed cycle sort operations
    vector<int> temp(dataList.begin(), dataList.end());

    int writes = cycleSortVector(temp);

    // Write back sorted values into std::list
    dataList.assign(temp.begin(), temp.end());

    cout << "Sorted Linked List using Cycle Sort: ";
    for (int val : dataList) cout << val << " ";
    cout << "\nWrites performed: " << writes << "\n";

    // Standard list sort using std::list::sort
    list<int> stlList = {4, 2, 9, 1, 5, 2, 8, 3, 7, 6};
    stlList.sort();
    cout << "Sorted using std::list::sort(): ";
    for (int val : stlList) cout << val << " ";
    cout << "\n";
}
```

## Tree Implementation

**Question:** Demonstrate `Cycle Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <set>
#include <algorithm>

using namespace std;

struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
};

int cycleSortTreeVector(vector<int>& arr) {
    int writes = 0;
    int n = arr.size();
    for (int cycle_start = 0; cycle_start <= n - 2; ++cycle_start) {
        int item = arr[cycle_start];
        int pos = cycle_start + count_if(arr.begin() + cycle_start + 1, arr.end(),
                                         [item](int val) { return val < item; });

        if (pos == cycle_start) continue;

        while (item == arr[pos]) pos++;

        if (pos != cycle_start) {
            swap(item, arr[pos]);
            writes++;
        }

        while (pos != cycle_start) {
            pos = cycle_start + count_if(arr.begin() + cycle_start + 1, arr.end(),
                                         [item](int val) { return val < item; });

            while (item == arr[pos]) pos++;

            if (item != arr[pos]) {
                swap(item, arr[pos]);
                writes++;
            }
        }
    }
    return writes;
}

void extractTreeElements(TreeNode* root, vector<int>& elements) {
    if (!root) return;
    extractTreeElements(root->left, elements);
    elements.push_back(root->val);
    extractTreeElements(root->right, elements);
}

void run_Cycle_Sort_Tree() {
    // Build binary tree
    TreeNode* root = new TreeNode(4);
    root->left = new TreeNode(2);
    root->right = new TreeNode(9);
    root->left->left = new TreeNode(1);
    root->left->right = new TreeNode(5);

    vector<int> elements;
    extractTreeElements(root, elements);

    cout << "Extracted Tree Elements: ";
    for (int val : elements) cout << val << " ";
    cout << "\n";

    // Sort extracted elements using Cycle Sort
    int writes = cycleSortTreeVector(elements);

    cout << "Sorted Tree Elements using Cycle Sort: ";
    for (int val : elements) cout << val << " ";
    cout << "\nWrites performed: " << writes << "\n";

    // BST structure sorting with std::multiset
    multiset<int> bstTree(elements.begin(), elements.end());
    cout << "Sorted Tree Elements using std::multiset (BST): ";
    for (int val : bstTree) cout << val << " ";
    cout << "\n";
}
```

## Complexity & Characteristics
- **Time Complexity:**
  - Best Case: $O(N^2)$
  - Average Case: $O(N^2)$
  - Worst Case: $O(N^2)$
- **Space Complexity:** $O(1)$ auxiliary space (in-place)
- **Memory Writes:** Minimum possible number of writes ($O(N)$ writes, each item written at most once if moved)
- **Stability:** Not stable

## Positives and Negatives
### Positives:
- Optimal number of memory writes; minimizes wear and tear on write-sensitive hardware like EEPROM/flash memory.
- In-place algorithm requiring $O(1)$ auxiliary space for arrays.
- Simple decomposition into permutation cycles.

### Negatives:
- Quadratic time complexity $O(N^2)$ across all cases.
- Unstable sorting algorithm.
- Not suited for large scale in-memory datasets compared to $O(N \log N)$ sorting algorithms.

