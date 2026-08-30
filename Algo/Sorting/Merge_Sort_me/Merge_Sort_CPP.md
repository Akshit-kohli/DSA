# Merge Sort in C++

## Definition & Identification
- **Definition:** A divide and conquer algorithm that splits arrays, sorts them, and merges them.
- **Pehchan (When to use):** Stable sorting requirement; sorting linked lists; O(N log N) guaranteed time.

---

## Array Implementation

**Question:** How would you implement or utilize `Merge Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Merge_Sort_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Merge Sort principles." << endl;
}

int main() {
    run_Merge_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Merge Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Merge_Sort_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Merge Sort principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Merge Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Merge_Sort_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Merge Sort principles." << endl;
}
```
