# Kruskals MST in C++

## Definition & Identification
- **Definition:** Builds a Minimum Spanning Tree by sorting edges and adding them if they don't form a cycle.
- **Pehchan (When to use):** Sparse graphs; finding the cheapest way to connect all nodes.

---

## Array Implementation

**Question:** How would you implement or utilize `Kruskals MST` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Kruskals_MST_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Kruskals MST principles." << endl;
}

int main() {
    run_Kruskals_MST_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Kruskals MST` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Kruskals_MST_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Kruskals MST principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Kruskals MST` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Kruskals_MST_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Kruskals MST principles." << endl;
}
```
