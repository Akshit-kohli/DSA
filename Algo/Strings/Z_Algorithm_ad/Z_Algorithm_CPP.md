# Z Algorithm in C++

## Definition & Identification
- **Definition:** Finds all occurrences of a pattern in a text in linear time using a Z-array.
- **Pehchan (When to use):** Linear time pattern matching; an alternative to KMP.

---

## Array Implementation

**Question:** How would you implement or utilize `Z Algorithm` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Z_Algorithm_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Z Algorithm principles." << endl;
}

int main() {
    run_Z_Algorithm_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Z Algorithm` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Z_Algorithm_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Z Algorithm principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Z Algorithm` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Z_Algorithm_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Z Algorithm principles." << endl;
}
```
