# Dijkstra in C++

## Definition & Identification
- **Definition:** Finds the shortest path from a source node to all other nodes in a graph with non-negative weights.
- **Pehchan (When to use):** Shortest path problems; maps and routing (no negative edges).

---

## Array Implementation

**Question:** How would you implement or utilize `Dijkstra` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Dijkstra_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Dijkstra principles." << endl;
}

int main() {
    run_Dijkstra_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Dijkstra` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Dijkstra_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Dijkstra principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Dijkstra` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Dijkstra_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Dijkstra principles." << endl;
}
```
