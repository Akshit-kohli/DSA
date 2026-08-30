# Binary Search in C++

## Definition & Identification
- **Definition:** Searches for a target element using the Binary Search strategy.
- **Pehchan (When to use):** Dependent on algorithm properties.

---

## Array Implementation

**Question:** How would you implement or utilize `Binary Search` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <cmath>

using namespace std;

void run_Binary_Search_Array() {
    vector<int> data = {1, 2, 4, 5, 9};
    int target = 4;
    bool found = binary_search(data.begin(), data.end(), target);
    if (found) cout << "Element found using std::binary_search." << endl;
    else cout << "Element not found." << endl;
}

int main() {
    run_Binary_Search_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Binary Search` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Binary_Search_LinkedList() {
    list<int> dataList = {1, 2, 4, 5, 9};
    int target = 4;
    bool found = binary_search(dataList.begin(), dataList.end(), target);
    if (found) cout << "Element found using std::binary_search on list." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Binary Search` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> 

using namespace std;

void run_Binary_Search_Tree() {
    set<int> dataTree = {1, 2, 4, 5, 9};
    int target = 4;
    auto it = dataTree.find(target); // set::find is O(log N)
    if (it != dataTree.end()) cout << "Element found using set::find." << endl;
}
```
