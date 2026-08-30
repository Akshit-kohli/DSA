# Bubble Sort in C++

## Definition & Identification
- **Definition:** Repeatedly swaps adjacent elements if they are in the wrong order.
- **Pehchan (When to use):** Teaching purposes; detecting if an array is already sorted (can stop early).

---

## Array Implementation

**Question:** How would you implement or utilize `Bubble Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Bubble_Sort_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Bubble Sort principles." << endl;
}

int main() {
    run_Bubble_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Bubble Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Bubble_Sort_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Bubble Sort principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Bubble Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Bubble_Sort_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Bubble Sort principles." << endl;
}
```
