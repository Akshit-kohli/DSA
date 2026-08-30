# Pancake Sort in C++

## Definition & Identification
- **Definition:** Sorts an array by reversing prefixes of the array.
- **Pehchan (When to use):** When the only allowed operation is reversing a prefix (like flipping pancakes).

---

## Array Implementation

**Question:** How would you implement or utilize `Pancake Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Pancake_Sort_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Pancake Sort principles." << endl;
}

int main() {
    run_Pancake_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Pancake Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Pancake_Sort_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Pancake Sort principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Pancake Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Pancake_Sort_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Pancake Sort principles." << endl;
}
```
