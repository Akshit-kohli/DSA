# Merge Sort in C++

## Definition & Identification
- **Definition:** A divide-and-conquer algorithm that recursively splits a collection into halves, sorts them, and merges the sorted halves.
- **Pehchan (When to use):** Stable sorting requirement; sorting linked lists; guaranteed $O(N \log N)$ worst-case time complexity.

---

## Array Implementation

**Question:** How would you implement or utilize `Merge Sort` on an Array using C++ and its STL?
**Answer:**
In C++, `std::stable_sort` from `<algorithm>` is the standard library implementation of Merge Sort (providing guaranteed $O(N \log N)$ time and maintaining relative order of equal elements). Below are both the STL approach (`std::stable_sort`) and a custom Merge Sort implementation on `std::vector<int>`.

```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

// --- Custom Merge Sort Implementation ---
void custom_merge(vector<int>& arr, int left, int mid, int right) {
    int n1 = mid - left + 1;
    int n2 = right - mid;

    vector<int> L(arr.begin() + left, arr.begin() + mid + 1);
    vector<int> R(arr.begin() + mid + 1, arr.begin() + right + 1);

    int i = 0, j = 0, k = left;
    while (i < n1 && j < n2) {
        if (L[i] <= R[j]) { // '<=' ensures stability
            arr[k++] = L[i++];
        } else {
            arr[k++] = R[j++];
        }
    }

    while (i < n1) arr[k++] = L[i++];
    while (j < n2) arr[k++] = R[j++];
}

void custom_merge_sort(vector<int>& arr, int left, int right) {
    if (left < right) {
        int mid = left + (right - left) / 2;
        custom_merge_sort(arr, left, mid);
        custom_merge_sort(arr, mid + 1, right);
        custom_merge(arr, left, mid, right);
    }
}

void run_Merge_Sort_Array() {
    vector<int> data = {38, 27, 43, 3, 9, 82, 10};

    // Method 1: Custom Merge Sort
    vector<int> customData = data;
    custom_merge_sort(customData, 0, customData.size() - 1);
    cout << "Custom Merge Sort Result: ";
    for (int num : customData) cout << num << " ";
    cout << endl;

    // Method 2: STL std::stable_sort (implements Merge Sort principles)
    vector<int> stlData = data;
    std::stable_sort(stlData.begin(), stlData.end());
    cout << "STL std::stable_sort Result: ";
    for (int num : stlData) cout << num << " ";
    cout << endl;
}

int main() {
    run_Merge_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Merge Sort` be adapted for a Linked List data structure in C++?
**Answer:**
Merge Sort is the ideal sorting algorithm for Linked Lists because it does not require random access and can rearrange pointers in $O(1)$ extra data space. C++ STL's `std::list::sort()` is implemented internally using Merge Sort. Below are both custom Linked List Merge Sort and STL `std::list::sort()`.

```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

// Custom Singly Linked List Node
struct ListNode {
    int val;
    ListNode* next;
    ListNode(int x) : val(x), next(nullptr) {}
};

// Merge two sorted linked lists
ListNode* mergeTwoLists(ListNode* l1, ListNode* l2) {
    ListNode dummy(0);
    ListNode* tail = &dummy;

    while (l1 && l2) {
        if (l1->val <= l2->val) {
            tail->next = l1;
            l1 = l1->next;
        } else {
            tail->next = l2;
            l2 = l2->next;
        }
        tail = tail->next;
    }
    tail->next = l1 ? l1 : l2;
    return dummy.next;
}

// Merge Sort on Linked List
ListNode* sortList(ListNode* head) {
    if (!head || !head->next) return head;

    // Fast and Slow pointer approach to find the midpoint
    ListNode* slow = head;
    ListNode* fast = head->next;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
    }

    ListNode* mid = slow->next;
    slow->next = nullptr; // Split the list into two halves

    ListNode* left = sortList(head);
    ListNode* right = sortList(mid);

    return mergeTwoLists(left, right);
}

void run_Merge_Sort_LinkedList() {
    // Method 1: Custom Linked List Merge Sort
    ListNode* head = new ListNode(38);
    head->next = new ListNode(27);
    head->next->next = new ListNode(43);
    head->next->next->next = new ListNode(3);
    head->next->next->next->next = new ListNode(9);

    head = sortList(head);

    cout << "Custom Linked List Merge Sort: ";
    ListNode* curr = head;
    while (curr) {
        cout << curr->val << " ";
        curr = curr->next;
    }
    cout << endl;

    // Method 2: std::list::sort (Built-in Merge Sort for doubly-linked lists)
    list<int> dataList = {38, 27, 43, 3, 9, 82, 10};
    dataList.sort(); // Uses Merge Sort internally
    cout << "std::list::sort Result: ";
    for (int x : dataList) cout << x << " ";
    cout << endl;
}

int main() {
    run_Merge_Sort_LinkedList();
    return 0;
}
```

## Tree Implementation

**Question:** Demonstrate `Merge Sort` operating on a Tree structure using C++.
**Answer:**
Merge Sort principles (divide-and-conquer, 2-way sorted merging) are widely used with trees — for example, merging two Binary Search Trees (BSTs) in $O(N + M)$ time by:
1. Extracting sorted elements via In-order traversal.
2. Merging the two sorted sequences using `std::merge` (the merge step of Merge Sort).
3. Reconstructing a balanced BST from the merged array using divide-and-conquer.

```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

struct TreeNode {
    int val;
    TreeNode *left, *right;
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
};

// In-order traversal to extract elements in sorted order from BST
void inorder(TreeNode* root, vector<int>& res) {
    if (!root) return;
    inorder(root->left, res);
    res.push_back(root->val);
    inorder(root->right, res);
}

// Divide-and-conquer construction of balanced BST from sorted vector
TreeNode* sortedVectorToBST(const vector<int>& nums, int start, int end) {
    if (start > end) return nullptr;
    int mid = start + (end - start) / 2;
    TreeNode* root = new TreeNode(nums[mid]);
    root->left = sortedVectorToBST(nums, start, mid - 1);
    root->right = sortedVectorToBST(nums, mid + 1, end);
    return root;
}

// Merge two BSTs into one balanced BST using the Merge step of Merge Sort
TreeNode* mergeTwoBSTs(TreeNode* root1, TreeNode* root2) {
    vector<int> list1, list2;
    inorder(root1, list1);
    inorder(root2, list2);

    // Merge two sorted vectors using std::merge (Merge Sort's merge phase)
    vector<int> merged(list1.size() + list2.size());
    std::merge(list1.begin(), list1.end(), list2.begin(), list2.end(), merged.begin());

    return sortedVectorToBST(merged, 0, merged.size() - 1);
}

void run_Merge_Sort_Tree() {
    // BST 1: values 1, 3, 5
    TreeNode* root1 = new TreeNode(3);
    root1->left = new TreeNode(1);
    root1->right = new TreeNode(5);

    // BST 2: values 2, 4, 6
    TreeNode* root2 = new TreeNode(4);
    root2->left = new TreeNode(2);
    root2->right = new TreeNode(6);

    TreeNode* mergedRoot = mergeTwoBSTs(root1, root2);

    vector<int> result;
    inorder(mergedRoot, result);
    cout << "Merged Balanced BST In-order: ";
    for (int val : result) cout << val << " ";
    cout << endl;
}

int main() {
    run_Merge_Sort_Tree();
    return 0;
}
```
