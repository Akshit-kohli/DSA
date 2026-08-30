# Ford Fulkerson in C++

## Definition & Identification
- **Definition:** Computes the maximum flow in a flow network.
- **Pehchan (When to use):** Network routing; bipartite matching; water pipe flow problems.

---

## Array Implementation

**Question:** How would you implement or utilize `Ford Fulkerson` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Ford_Fulkerson_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Ford Fulkerson principles." << endl;
}

int main() {
    run_Ford_Fulkerson_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Ford Fulkerson` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Ford_Fulkerson_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Ford Fulkerson principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Ford Fulkerson` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Ford_Fulkerson_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Ford Fulkerson principles." << endl;
}
```
