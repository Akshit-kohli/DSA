# Exponential Search in C++

## Definition & Identification
- **Definition:** Searches for a target element using the Exponential Search strategy.
- **Pehchan (When to use):** Dependent on algorithm properties.

---

## Array Implementation

**Question:** How would you implement or utilize `Exponential Search` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <cmath>

using namespace std;

void run_Exponential_Search_Array() {
    vector<int> data = {1, 2, 4, 5, 9, 12, 15, 20};
    int target = 9;
    int n = data.size();
    bool found = false;
    if (data[0] == target) found = true;
    else {
        int i = 1;
        while (i < n && data[i] <= target) i *= 2;
        auto first = data.begin() + i / 2;
        auto last = data.begin() + min(i, n);
        found = binary_search(first, last, target);
    }
    if (found) cout << "Element found using Exponential Search." << endl;
}

int main() {
    run_Exponential_Search_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Exponential Search` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Exponential_Search_LinkedList() {
    cout << "Exponential Search not applicable to list." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Exponential Search` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> 

using namespace std;

void run_Exponential_Search_Tree() {
    cout << "Exponential Search not applicable to trees." << endl;
}
```
