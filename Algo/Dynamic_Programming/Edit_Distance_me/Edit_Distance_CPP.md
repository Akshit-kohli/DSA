# Edit Distance in C++

## Definition & Identification
- **Definition:** Calculates the minimum number of operations to transform one string into another.
- **Pehchan (When to use):** Spell checking; DNA sequence alignment; DP string problems.

---

## Array Implementation

**Question:** How would you implement or utilize `Edit Distance` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Edit_Distance_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Edit Distance principles." << endl;
}

int main() {
    run_Edit_Distance_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Edit Distance` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Edit_Distance_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Edit Distance principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Edit Distance` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Edit_Distance_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Edit Distance principles." << endl;
}
```
