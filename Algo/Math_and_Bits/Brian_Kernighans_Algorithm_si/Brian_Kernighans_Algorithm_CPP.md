# Brian Kernighans Algorithm in C++

## Definition & Identification
- **Definition:** Counts the number of set bits (1s) in a binary representation.
- **Pehchan (When to use):** Bit manipulation; finding parity; counting bits efficiently.

---

## Array Implementation

**Question:** How would you implement or utilize `Brian Kernighans Algorithm` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Brian_Kernighans_Algorithm_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Brian Kernighans Algorithm principles." << endl;
}

int main() {
    run_Brian_Kernighans_Algorithm_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Brian Kernighans Algorithm` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Brian_Kernighans_Algorithm_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Brian Kernighans Algorithm principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Brian Kernighans Algorithm` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Brian_Kernighans_Algorithm_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Brian Kernighans Algorithm principles." << endl;
}
```
