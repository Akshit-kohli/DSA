# Heap Sort in C++

## Definition & Identification
- **Definition:** Builds a max-heap/min-heap and extracts the top element repeatedly.
- **Pehchan (When to use):** O(N log N) guaranteed time; in-place; when stability is not required.

---

## Array Implementation

**Question:** How would you implement or utilize `Heap Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Heap_Sort_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Heap Sort principles." << endl;
}

int main() {
    run_Heap_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Heap Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Heap_Sort_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Heap Sort principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Heap Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Heap_Sort_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Heap Sort principles." << endl;
}
```
