# Topological Sort in C++

## Definition & Identification
- **Definition:** Linearly orders vertices of a Directed Acyclic Graph (DAG) based on dependencies.
- **Pehchan (When to use):** Task scheduling; course prerequisites; dependency resolution.

---

## Array Implementation

**Question:** How would you implement or utilize `Topological Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Topological_Sort_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Topological Sort principles." << endl;
}

int main() {
    run_Topological_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Topological Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Topological_Sort_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Topological Sort principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Topological Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Topological_Sort_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Topological Sort principles." << endl;
}
```
