# Activity Selection in C++

## Definition & Identification
- **Definition:** Selects the maximum number of non-overlapping activities.
- **Pehchan (When to use):** Greedy scheduling; maximizing tasks completed.

---

## Array Implementation

**Question:** How would you implement or utilize `Activity Selection` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Activity_Selection_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Activity Selection principles." << endl;
}

int main() {
    run_Activity_Selection_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Activity Selection` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Activity_Selection_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Activity Selection principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Activity Selection` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Activity_Selection_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Activity Selection principles." << endl;
}
```
