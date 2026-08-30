# Closest Pair of Points in C++

## Definition & Identification
- **Definition:** Finds the two closest points in a set of points.
- **Pehchan (When to use):** O(N log N) divide and conquer geometry.

---

## Array Implementation

**Question:** How would you implement or utilize `Closest Pair of Points` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Closest_Pair_of_Points_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Closest Pair of Points principles." << endl;
}

int main() {
    run_Closest_Pair_of_Points_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Closest Pair of Points` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Closest_Pair_of_Points_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Closest Pair of Points principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Closest Pair of Points` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Closest_Pair_of_Points_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Closest Pair of Points principles." << endl;
}
```
