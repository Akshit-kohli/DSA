# Linear Search in C++

## Definition & Identification
- **Definition:** Searches for a target element using the Linear Search strategy.
- **Pehchan (When to use):** Dependent on algorithm properties.

---

## Array Implementation

**Question:** How would you implement or utilize `Linear Search` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <cmath>

using namespace std;

void run_Linear_Search_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    int target = 9;
    auto it = find(data.begin(), data.end(), target);
    if (it != data.end()) cout << "Element found using std::find." << endl;
}

int main() {
    run_Linear_Search_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Linear Search` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Linear_Search_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    int target = 9;
    auto it = find(dataList.begin(), dataList.end(), target);
    if (it != dataList.end()) cout << "Element found using std::find on list." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Linear Search` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> 

using namespace std;

void run_Linear_Search_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5};
    int target = 9;
    auto it = find(dataTree.begin(), dataTree.end(), target);
    if (it != dataTree.end()) cout << "Element found using std::find on tree." << endl;
}
```
