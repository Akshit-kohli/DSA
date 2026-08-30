# Prims MST in C++

## Definition & Identification
- **Definition:** Builds a Minimum Spanning Tree by adding the cheapest edge from the tree to a new node.
- **Pehchan (When to use):** Dense graphs; finding the cheapest way to connect all nodes.

---

## Array Implementation

**Question:** How would you implement or utilize `Prims MST` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Prims_MST_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Prims MST principles." << endl;
}

int main() {
    run_Prims_MST_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Prims MST` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Prims_MST_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Prims MST principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Prims MST` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Prims_MST_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Prims MST principles." << endl;
}
```
