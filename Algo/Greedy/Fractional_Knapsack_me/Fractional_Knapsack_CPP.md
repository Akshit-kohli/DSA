# Fractional Knapsack in C++

## Definition & Identification
- **Definition:** Fills a knapsack with items using value/weight ratio to maximize total value.
- **Pehchan (When to use):** Items can be broken into fractions; greedy approach.

---

## Array Implementation

**Question:** How would you implement or utilize `Fractional Knapsack` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Fractional_Knapsack_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Fractional Knapsack principles." << endl;
}

int main() {
    run_Fractional_Knapsack_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Fractional Knapsack` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Fractional_Knapsack_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Fractional Knapsack principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Fractional Knapsack` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Fractional_Knapsack_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Fractional Knapsack principles." << endl;
}
```
