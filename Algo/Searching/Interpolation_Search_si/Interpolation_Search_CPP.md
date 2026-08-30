# Interpolation Search in C++

## Definition & Identification
- **Definition:** Searches for a target element using the Interpolation Search strategy.
- **Pehchan (When to use):** Dependent on algorithm properties.

---

## Array Implementation

**Question:** How would you implement or utilize `Interpolation Search` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <cmath>

using namespace std;

void run_Interpolation_Search_Array() {
    vector<int> data = {1, 2, 4, 5, 9, 12, 15, 20};
    int target = 9;
    int n = data.size();
    int lo = 0, hi = n - 1;
    bool found = false;
    while (lo <= hi && target >= data[lo] && target <= data[hi]) {
        if (lo == hi) {
            if (data[lo] == target) found = true;
            break;
        }
        int pos = lo + (((double)(hi - lo) / (data[hi] - data[lo])) * (target - data[lo]));
        if (data[pos] == target) {
            found = true;
            break;
        }
        if (data[pos] < target) lo = pos + 1;
        else hi = pos - 1;
    }
    if (found) cout << "Element found using Interpolation Search." << endl;
}

int main() {
    run_Interpolation_Search_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Interpolation Search` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Interpolation_Search_LinkedList() {
    cout << "Interpolation Search not applicable to list." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Interpolation Search` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> 

using namespace std;

void run_Interpolation_Search_Tree() {
    cout << "Interpolation Search not applicable to trees." << endl;
}
```
