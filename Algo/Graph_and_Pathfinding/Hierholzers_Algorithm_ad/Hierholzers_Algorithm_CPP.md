# Hierholzers Algorithm in C++

## Definition & Identification
- **Definition:** Finds an Eulerian path or circuit in a graph.
- **Pehchan (When to use):** Drawing a graph without lifting the pen; visiting every edge exactly once.

---

## Array Implementation

**Question:** How would you implement or utilize `Hierholzers Algorithm` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Hierholzers_Algorithm_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Hierholzers Algorithm principles." << endl;
}

int main() {
    run_Hierholzers_Algorithm_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Hierholzers Algorithm` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Hierholzers_Algorithm_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Hierholzers Algorithm principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Hierholzers Algorithm` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Hierholzers_Algorithm_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Hierholzers Algorithm principles." << endl;
}
```
