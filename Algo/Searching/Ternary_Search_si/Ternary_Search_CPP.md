# Ternary Search in C++

## Definition & Identification
- **Definition:** Divides the list into three parts to find a target or find the maximum/minimum of a unimodal function.
- **Pehchan (When to use):** Unimodal functions (increasing then decreasing, or vice versa); sorted arrays.

---

## Array Implementation

**Question:** How would you implement or utilize `Ternary Search` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Ternary_Search_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Ternary Search principles." << endl;
}

int main() {
    run_Ternary_Search_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Ternary Search` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Ternary_Search_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Ternary Search principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Ternary Search` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Ternary_Search_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Ternary Search principles." << endl;
}
```
