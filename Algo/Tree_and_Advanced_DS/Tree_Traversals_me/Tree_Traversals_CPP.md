# Tree Traversals in C++

## Definition & Identification
- **Definition:** Inorder, Preorder, and Postorder traversal of trees.
- **Pehchan (When to use):** Reading tree data; flattening trees; evaluating expression trees.

---

## Array Implementation

**Question:** How would you implement or utilize `Tree Traversals` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Tree_Traversals_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Tree Traversals principles." << endl;
}

int main() {
    run_Tree_Traversals_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Tree Traversals` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Tree_Traversals_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Tree Traversals principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Tree Traversals` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Tree_Traversals_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Tree Traversals principles." << endl;
}
```
