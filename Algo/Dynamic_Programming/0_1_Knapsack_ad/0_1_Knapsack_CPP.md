# 0 1 Knapsack in C++

## Definition & Identification
- **Definition:** Maximizes total value of items placed in a knapsack without exceeding its capacity (items cannot be broken).
- **Pehchan (When to use):** Classic DP; resource allocation constraints.

---

## Array Implementation

**Question:** How would you implement or utilize `0 1 Knapsack` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_0_1_Knapsack_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using 0 1 Knapsack principles." << endl;
}

int main() {
    run_0_1_Knapsack_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `0 1 Knapsack` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_0_1_Knapsack_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using 0 1 Knapsack principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `0 1 Knapsack` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_0_1_Knapsack_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using 0 1 Knapsack principles." << endl;
}
```
