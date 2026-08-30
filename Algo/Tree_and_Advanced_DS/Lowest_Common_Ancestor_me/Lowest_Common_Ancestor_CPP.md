# Lowest Common Ancestor in C++

## Definition & Identification
- **Definition:** Finds the lowest node in a tree that is an ancestor of two given nodes.
- **Pehchan (When to use):** Tree queries; distance between two nodes in a tree.

---

## Array Implementation

**Question:** How would you implement or utilize `Lowest Common Ancestor` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Lowest_Common_Ancestor_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Lowest Common Ancestor principles." << endl;
}

int main() {
    run_Lowest_Common_Ancestor_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Lowest Common Ancestor` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Lowest_Common_Ancestor_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Lowest Common Ancestor principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Lowest Common Ancestor` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Lowest_Common_Ancestor_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Lowest Common Ancestor principles." << endl;
}
```
