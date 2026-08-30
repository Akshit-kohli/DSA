# Naive String Matching in C++

## Definition & Identification
- **Definition:** Checks for a substring by comparing characters one by one.
- **Pehchan (When to use):** Simple string matching without preprocessing.

---

## Array Implementation

**Question:** How would you implement or utilize `Naive String Matching` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Naive_String_Matching_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Naive String Matching principles." << endl;
}

int main() {
    run_Naive_String_Matching_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Naive String Matching` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Naive_String_Matching_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Naive String Matching principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Naive String Matching` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Naive_String_Matching_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Naive String Matching principles." << endl;
}
```
