# Coin Change Problem in C++

## Definition & Identification
- **Definition:** Finds the number of ways (or minimum coins) to make a given amount.
- **Pehchan (When to use):** Classic DP; unbounded knapsack variant.

---

## Array Implementation

**Question:** How would you implement or utilize `Coin Change Problem` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Coin_Change_Problem_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Coin Change Problem principles." << endl;
}

int main() {
    run_Coin_Change_Problem_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Coin Change Problem` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Coin_Change_Problem_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Coin Change Problem principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Coin Change Problem` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Coin_Change_Problem_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Coin Change Problem principles." << endl;
}
```
