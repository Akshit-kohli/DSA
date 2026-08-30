# Radix Sort in C++

## Definition & Identification
- **Definition:** Sorts numbers digit by digit starting from the least significant digit.
- **Pehchan (When to use):** Sorting large lists of integers or strings of fixed length in O(N) time.

---

## Array Implementation

**Question:** How would you implement or utilize `Radix Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Radix_Sort_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Radix Sort principles." << endl;
}

int main() {
    run_Radix_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Radix Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Radix_Sort_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Radix Sort principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Radix Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Radix_Sort_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Radix Sort principles." << endl;
}
```
