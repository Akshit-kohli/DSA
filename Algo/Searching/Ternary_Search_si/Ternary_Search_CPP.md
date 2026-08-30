# Ternary Search in C++

## Definition & Identification
- **Definition:** Searches for a target element using the Ternary Search strategy.
- **Pehchan (When to use):** Dependent on algorithm properties.

---

## Array Implementation

**Question:** How would you implement or utilize `Ternary Search` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <cmath>

using namespace std;

void run_Ternary_Search_Array() {
    vector<int> data = {1, 2, 4, 5, 9, 12, 15, 20};
    int target = 9;
    int l = 0, r = data.size() - 1;
    bool found = false;
    while (l <= r) {
        int mid1 = l + (r - l) / 3;
        int mid2 = r - (r - l) / 3;
        if (data[mid1] == target || data[mid2] == target) {
            found = true;
            break;
        }
        if (target < data[mid1]) r = mid1 - 1;
        else if (target > data[mid2]) l = mid2 + 1;
        else {
            l = mid1 + 1;
            r = mid2 - 1;
        }
    }
    if (found) cout << "Element found using Ternary Search." << endl;
}

int main() {
    run_Ternary_Search_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Ternary Search` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Ternary_Search_LinkedList() {
    cout << "Ternary Search not applicable to list." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Ternary Search` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> 

using namespace std;

void run_Ternary_Search_Tree() {
    cout << "Ternary Search not applicable to trees." << endl;
}
```
