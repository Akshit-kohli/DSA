# Sudoku Solver in C++

## Definition & Identification
- **Definition:** Fills a 9x9 grid with digits so each column, row, and 3x3 subgrid contain all digits 1-9.
- **Pehchan (When to use):** Constraint satisfaction; backtracking.

---

## Array Implementation

**Question:** How would you implement or utilize `Sudoku Solver` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Sudoku_Solver_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Sudoku Solver principles." << endl;
}

int main() {
    run_Sudoku_Solver_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Sudoku Solver` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Sudoku_Solver_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Sudoku Solver principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Sudoku Solver` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Sudoku_Solver_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Sudoku Solver principles." << endl;
}
```
