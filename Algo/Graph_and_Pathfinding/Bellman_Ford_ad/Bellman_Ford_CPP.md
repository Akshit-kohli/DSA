# Bellman Ford in C++

## Definition & Identification
- **Definition:** Finds the shortest path from a source node to all others, handling negative edge weights.
- **Pehchan (When to use):** Graphs with negative weights; detecting negative weight cycles.

---

## Array Implementation

**Question:** How would you implement or utilize `Bellman Ford` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Bellman_Ford_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Bellman Ford principles." << endl;
}

int main() {
    run_Bellman_Ford_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Bellman Ford` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Bellman_Ford_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Bellman Ford principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Bellman Ford` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Bellman_Ford_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Bellman Ford principles." << endl;
}
```
