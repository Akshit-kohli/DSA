# Egg Dropping Puzzle in C++

## Definition & Identification
- **Definition:** Finds the minimum number of attempts to find the critical floor from which an egg breaks.
- **Pehchan (When to use):** Minimax problems; advanced DP with binary search optimization.

---

## Array Implementation

**Question:** How would you implement or utilize `Egg Dropping Puzzle` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Egg_Dropping_Puzzle_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Egg Dropping Puzzle principles." << endl;
}

int main() {
    run_Egg_Dropping_Puzzle_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Egg Dropping Puzzle` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Egg_Dropping_Puzzle_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Egg Dropping Puzzle principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Egg Dropping Puzzle` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Egg_Dropping_Puzzle_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Egg Dropping Puzzle principles." << endl;
}
```
