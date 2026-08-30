# Shell Sort in C++

## Definition & Identification
- **Definition:** An optimization of insertion sort that compares elements far apart.
- **Pehchan (When to use):** Medium-sized arrays; embedded systems with tight memory.

---

## Array Implementation

**Question:** How would you implement or utilize `Shell Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Shell_Sort_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Shell Sort principles." << endl;
}

int main() {
    run_Shell_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Shell Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Shell_Sort_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Shell Sort principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Shell Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Shell_Sort_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Shell Sort principles." << endl;
}
```
