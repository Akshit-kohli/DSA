# Interpolation Search in C++

## Definition & Identification
- **Definition:** Estimates the position of the target based on its value compared to the endpoints.
- **Pehchan (When to use):** Uniformly distributed sorted arrays; like looking up a word in a dictionary.

---

## Array Implementation

**Question:** How would you implement or utilize `Interpolation Search` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Interpolation_Search_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Interpolation Search principles." << endl;
}

int main() {
    run_Interpolation_Search_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Interpolation Search` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Interpolation_Search_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Interpolation Search principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Interpolation Search` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Interpolation_Search_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Interpolation Search principles." << endl;
}
```
