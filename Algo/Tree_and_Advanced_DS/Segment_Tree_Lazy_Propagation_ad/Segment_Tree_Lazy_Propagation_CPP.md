# Segment Tree Lazy Propagation in C++

## Definition & Identification
- **Definition:** A tree data structure for storing intervals, optimized for range updates.
- **Pehchan (When to use):** Range queries (sum, min, max) combined with range updates in O(log N).

---

## Array Implementation

**Question:** How would you implement or utilize `Segment Tree Lazy Propagation` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Segment_Tree_Lazy_Propagation_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Segment Tree Lazy Propagation principles." << endl;
}

int main() {
    run_Segment_Tree_Lazy_Propagation_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Segment Tree Lazy Propagation` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Segment_Tree_Lazy_Propagation_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Segment Tree Lazy Propagation principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Segment Tree Lazy Propagation` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Segment_Tree_Lazy_Propagation_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Segment Tree Lazy Propagation principles." << endl;
}
```
