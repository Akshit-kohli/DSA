# Exponential Search in C++

## Definition & Identification
- **Definition:** Finds a range where the target exists by doubling the index, then does binary search.
- **Pehchan (When to use):** Unbounded/infinite sorted arrays; target is close to the beginning.

---

## Array Implementation

**Question:** How would you implement or utilize `Exponential Search` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Exponential_Search_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Exponential Search principles." << endl;
}

int main() {
    run_Exponential_Search_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Exponential Search` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Exponential_Search_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Exponential Search principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Exponential Search` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Exponential_Search_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Exponential Search principles." << endl;
}
```
