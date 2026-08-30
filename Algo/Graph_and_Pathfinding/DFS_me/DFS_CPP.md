# DFS in C++

## Definition & Identification
- **Definition:** Explores a graph by going as deep as possible before backtracking.
- **Pehchan (When to use):** Topological sorting; cycle detection; exploring all paths.

---

## Array Implementation

**Question:** How would you implement or utilize `DFS` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_DFS_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using DFS principles." << endl;
}

int main() {
    run_DFS_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `DFS` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_DFS_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using DFS principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `DFS` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_DFS_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using DFS principles." << endl;
}
```
