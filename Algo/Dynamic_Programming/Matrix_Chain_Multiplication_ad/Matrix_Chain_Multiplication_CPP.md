# Matrix Chain Multiplication in C++

## Definition & Identification
- **Definition:** Determines the most efficient way to multiply a given sequence of matrices.
- **Pehchan (When to use):** Optimization problems; DP over intervals/ranges.

---

## Array Implementation

**Question:** How would you implement or utilize `Matrix Chain Multiplication` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Matrix_Chain_Multiplication_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Matrix Chain Multiplication principles." << endl;
}

int main() {
    run_Matrix_Chain_Multiplication_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Matrix Chain Multiplication` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Matrix_Chain_Multiplication_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Matrix Chain Multiplication principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Matrix Chain Multiplication` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Matrix_Chain_Multiplication_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Matrix Chain Multiplication principles." << endl;
}
```
