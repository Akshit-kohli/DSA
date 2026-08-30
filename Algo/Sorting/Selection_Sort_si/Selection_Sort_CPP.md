# Selection Sort in C++

## Definition & Identification
- **Definition:** Repeatedly finds the minimum element and places it at the beginning.
- **Pehchan (When to use):** When memory writes are costly; makes at most O(N) swaps.

---

## Array Implementation

**Question:** How would you implement or utilize `Selection Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void selectionSort(vector<int>& arr) {
    for (size_t i = 0; i < arr.size(); ++i) {
        // Find minimum element in unsorted range [i, end)
        auto min_it = min_element(arr.begin() + i, arr.end());
        // Place minimum element at the beginning of unsorted range
        if (min_it != arr.begin() + i) {
            iter_swap(arr.begin() + i, min_it);
        }
    }
}

void run_Selection_Sort_Array() {
    vector<int> data = {64, 25, 12, 22, 11};
    
    cout << "Original Array: ";
    for (int x : data) cout << x << " ";
    cout << endl;
    
    selectionSort(data);
    
    cout << "Sorted Array using Selection Sort: ";
    for (int x : data) cout << x << " ";
    cout << endl;
}

int main() {
    run_Selection_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Selection Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void selectionSortLinkedList(list<int>& lst) {
    for (auto it = lst.begin(); it != lst.end(); ++it) {
        // Find minimum element in the remaining unsorted sublist using std::min_element
        auto min_it = min_element(it, lst.end());
        if (min_it != it) {
            iter_swap(it, min_it);
        }
    }
}

void run_Selection_Sort_LinkedList() {
    list<int> dataList = {64, 25, 12, 22, 11};
    
    cout << "Original Linked List: ";
    for (int x : dataList) cout << x << " ";
    cout << endl;
    
    selectionSortLinkedList(dataList);
    
    cout << "Sorted Linked List using Selection Sort: ";
    for (int x : dataList) cout << x << " ";
    cout << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Selection Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::multiset as an inbuilt balanced Binary Search Tree (Red-Black Tree)

using namespace std;

void run_Selection_Sort_Tree() {
    multiset<int> dataTree = {64, 25, 12, 22, 11};
    
    cout << "Original Tree Elements: ";
    for (int x : dataTree) cout << x << " ";
    cout << endl;
    
    // Selection sort principle on a BST: repeatedly select and extract the minimum element (leftmost node)
    cout << "Sorted output by repeatedly selecting minimum from BST: ";
    while (!dataTree.empty()) {
        auto min_it = dataTree.begin(); // Minimum element in BST
        cout << *min_it << " ";
        dataTree.erase(min_it);
    }
    cout << endl;
}
```
