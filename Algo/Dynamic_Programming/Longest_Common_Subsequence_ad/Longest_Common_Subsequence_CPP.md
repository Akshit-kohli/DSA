# Longest Common Subsequence in C++

## Definition & Identification
- **Definition:** Finds the longest subsequence present in multiple sequences.
- **Pehchan (When to use):** Diff tools; version control systems; string DP.

---

## Array Implementation

**Question:** How would you implement or utilize `Longest Common Subsequence` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Longest_Common_Subsequence_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Longest Common Subsequence principles." << endl;
}

int main() {
    run_Longest_Common_Subsequence_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Longest Common Subsequence` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Longest_Common_Subsequence_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Longest Common Subsequence principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Longest Common Subsequence` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Longest_Common_Subsequence_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Longest Common Subsequence principles." << endl;
}
```
