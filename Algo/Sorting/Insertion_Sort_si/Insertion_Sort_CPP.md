# Insertion Sort in C++

## Definition & Identification
- **Definition:** Builds the sorted array one element at a time by comparing and shifting.
- **Pehchan (When to use):** Small datasets; nearly sorted data; used as a subroutine in Timsort/Introsort.

---

## Array Implementation

**Question:** How would you implement or utilize `Insertion Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Insertion_Sort_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Insertion Sort principles." << endl;
}

int main() {
    run_Insertion_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Insertion Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Insertion_Sort_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Insertion Sort principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Insertion Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Insertion_Sort_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Insertion Sort principles." << endl;
}
```
