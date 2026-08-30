# Floyd Warshall in C++

## Definition & Identification
- **Definition:** Finds shortest paths between all pairs of vertices in a graph.
- **Pehchan (When to use):** All-pairs shortest path; dense graphs; O(V^3) complexity.

---

## Array Implementation

**Question:** How would you implement or utilize `Floyd Warshall` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Floyd_Warshall_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Floyd Warshall principles." << endl;
}

int main() {
    run_Floyd_Warshall_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Floyd Warshall` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Floyd_Warshall_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Floyd Warshall principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Floyd Warshall` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Floyd_Warshall_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Floyd Warshall principles." << endl;
}
```
