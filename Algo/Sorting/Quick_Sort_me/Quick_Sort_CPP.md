# Quick Sort in C++

## Definition & Identification
- **Definition:** Picks a pivot and partitions the array into smaller and larger elements.
- **Pehchan (When to use):** General purpose fast sorting; in-place O(N log N) average time.

---

## Array Implementation

**Question:** How would you implement or utilize `Quick Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

// Custom Quick Sort Partition (Lomuto Partition Scheme)
int partition(vector<int>& arr, int low, int high) {
    int pivot = arr[high];
    int i = low - 1;
    for (int j = low; j < high; ++j) {
        if (arr[j] < pivot) {
            ++i;
            swap(arr[i], arr[j]);
        }
    }
    swap(arr[i + 1], arr[high]);
    return i + 1;
}

void quickSort(vector<int>& arr, int low, int high) {
    if (low < high) {
        int pi = partition(arr, low, high);
        quickSort(arr, low, pi - 1);
        quickSort(arr, pi + 1, high);
    }
}

void run_Quick_Sort_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    cout << "Original Array: ";
    for (int x : data) cout << x << " ";
    cout << endl;

    // 1. Custom Quick Sort Implementation
    quickSort(data, 0, data.size() - 1);
    cout << "Sorted Array (Custom Quick Sort): ";
    for (int x : data) cout << x << " ";
    cout << endl;

    // 2. Leveraging C++ STL std::sort (IntroSort: Quick Sort + Heap Sort + Insertion Sort)
    vector<int> dataSTL = {4, 2, 9, 1, 5};
    sort(dataSTL.begin(), dataSTL.end());
    cout << "Sorted Array (std::sort): ";
    for (int x : dataSTL) cout << x << " ";
    cout << endl;
}

int main() {
    run_Quick_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Quick Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

struct ListNode {
    int val;
    ListNode* next;
    ListNode(int x) : val(x), next(nullptr) {}
};

ListNode* getTail(ListNode* cur) {
    while (cur && cur->next) cur = cur->next;
    return cur;
}

ListNode* partitionList(ListNode* low, ListNode* high) {
    int pivot = high->val;
    ListNode* i = low;
    for (ListNode* j = low; j != high; j = j->next) {
        if (j->val < pivot) {
            swap(i->val, j->val);
            i = i->next;
        }
    }
    swap(i->val, high->val);
    return i;
}

void quickSortList(ListNode* low, ListNode* high) {
    if (high && low != high && low != high->next) {
        ListNode* pi = partitionList(low, high);
        if (pi != low) {
            ListNode* prev = low;
            while (prev->next != pi) {
                prev = prev->next;
            }
            quickSortList(low, prev);
        }
        quickSortList(pi->next, high);
    }
}

void run_Quick_Sort_LinkedList() {
    // 1. Custom Quick Sort on Singly Linked List
    ListNode* head = new ListNode(4);
    head->next = new ListNode(2);
    head->next->next = new ListNode(9);
    head->next->next->next = new ListNode(1);
    head->next->next->next->next = new ListNode(5);

    quickSortList(head, getTail(head));

    cout << "Sorted Custom Linked List: ";
    ListNode* curr = head;
    while (curr) {
        cout << curr->val << " ";
        curr = curr->next;
    }
    cout << endl;

    // 2. Using std::list::sort
    list<int> dataList = {4, 2, 9, 1, 5};
    dataList.sort();
    cout << "Sorted std::list: ";
    for (int x : dataList) cout << x << " ";
    cout << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Quick Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

// Quick Sort partition structure is isomorphic to a Binary Search Tree (BST)
struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
};

TreeNode* insertBST(TreeNode* root, int val) {
    if (!root) return new TreeNode(val);
    if (val < root->val)
        root->left = insertBST(root->left, val);
    else
        root->right = insertBST(root->right, val);
    return root;
}

void inorder(TreeNode* root) {
    if (!root) return;
    inorder(root->left);
    cout << root->val << " ";
    inorder(root->right);
}

void run_Quick_Sort_Tree() {
    vector<int> data = {4, 2, 9, 1, 5};
    TreeNode* root = nullptr;
    for (int x : data) {
        root = insertBST(root, x);
    }

    cout << "Processed Tree (In-order traversal of BST): ";
    inorder(root);
    cout << endl;

    // Using std::set (Balanced BST)
    set<int> dataTree(data.begin(), data.end());
    cout << "Processed Tree with std::set: ";
    for (int x : dataTree) cout << x << " ";
    cout << endl;
}
```

## Complexity
- **Time Complexity:**
  - Best Case: $O(N \log N)$
  - Average Case: $O(N \log N)$
  - Worst Case: $O(N^2)$
- **Space Complexity:** $O(\log N)$ auxiliary stack space for recursion ($O(N)$ worst case).

## Positives and Negatives
### Positives:
- In-place algorithm with exceptional cache locality and practical performance.
- Foundation of `std::sort` in the C++ Standard Template Library.

### Negatives:
- Unstable sort.
- Susceptible to $O(N^2)$ performance degradation on worst-case pivot selections unless randomized or median-of-three pivots are used.
