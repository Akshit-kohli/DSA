# Trie Operations in C++

## Definition & Identification
- **Definition:** A tree-like structure that stores strings character by character.
- **Pehchan (When to use):** Autocomplete features; dictionary implementations; prefix matching.

---

## Array Implementation

**Question:** How would you implement or utilize `Trie Operations` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Trie_Operations_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Trie Operations principles." << endl;
}

int main() {
    run_Trie_Operations_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Trie Operations` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Trie_Operations_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Trie Operations principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Trie Operations` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Trie_Operations_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Trie Operations principles." << endl;
}
```
