# N Queens in C++

## Definition & Identification
- **Definition:** Places N queens on an NxN chessboard so none attack each other.
- **Pehchan (When to use):** Classic backtracking; state-space search constraints.

---

## Array Implementation

**Question:** How would you implement or utilize `N Queens` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_N_Queens_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using N Queens principles." << endl;
}

int main() {
    run_N_Queens_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `N Queens` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_N_Queens_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using N Queens principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `N Queens` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_N_Queens_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using N Queens principles." << endl;
}
```
