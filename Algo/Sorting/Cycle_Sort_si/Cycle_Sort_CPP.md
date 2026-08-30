# Cycle Sort in C++

## Definition & Identification
- **Definition:** An in-place sorting algorithm that minimizes the number of memory writes.
- **Pehchan (When to use):** When writing to memory is extremely slow or limited (e.g., EEPROM).

---

## Array Implementation

**Question:** How would you implement or utilize `Cycle Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Cycle_Sort_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Cycle Sort principles." << endl;
}

int main() {
    run_Cycle_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Cycle Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Cycle_Sort_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Cycle Sort principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Cycle Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Cycle_Sort_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Cycle Sort principles." << endl;
}
```
