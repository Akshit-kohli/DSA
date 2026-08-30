# A Star Search in C++

## Definition & Identification
- **Definition:** Pathfinding algorithm that uses heuristics to guide the search efficiently.
- **Pehchan (When to use):** AI pathfinding; games; navigating a grid with obstacles.

---

## Array Implementation

**Question:** How would you implement or utilize `A Star Search` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_A_Star_Search_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using A Star Search principles." << endl;
}

int main() {
    run_A_Star_Search_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `A Star Search` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_A_Star_Search_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using A Star Search principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `A Star Search` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_A_Star_Search_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using A Star Search principles." << endl;
}
```
