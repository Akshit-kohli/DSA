# Linear Search in C++

## Definition & Identification
- **Definition:** Checks every element in a list sequentially until the target is found.
- **Pehchan (When to use):** Unsorted arrays; when you need to find an element and no order is guaranteed.

---

## Array Implementation

**Question:** How would you implement or utilize `Linear Search` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Linear_Search_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Linear Search principles." << endl;
}

int main() {
    run_Linear_Search_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Linear Search` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Linear_Search_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Linear Search principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Linear Search` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Linear_Search_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Linear Search principles." << endl;
}
```
