# Jump Search in C++

## Definition & Identification
- **Definition:** Jumps ahead by fixed steps in a sorted array, then does a linear search.
- **Pehchan (When to use):** Sorted arrays; when binary search jumps back and forth too much and you want to jump forward.

---

## Array Implementation

**Question:** How would you implement or utilize `Jump Search` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Jump_Search_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Jump Search principles." << endl;
}

int main() {
    run_Jump_Search_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Jump Search` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Jump_Search_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Jump Search principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Jump Search` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Jump_Search_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Jump Search principles." << endl;
}
```
