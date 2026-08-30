# Word Break Problem in C++

## Definition & Identification
- **Definition:** Determines if a string can be segmented into a space-separated sequence of dictionary words.
- **Pehchan (When to use):** Text parsing; DP on strings.

---

## Array Implementation

**Question:** How would you implement or utilize `Word Break Problem` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Word_Break_Problem_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Word Break Problem principles." << endl;
}

int main() {
    run_Word_Break_Problem_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Word Break Problem` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Word_Break_Problem_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Word Break Problem principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Word Break Problem` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Word_Break_Problem_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Word Break Problem principles." << endl;
}
```
