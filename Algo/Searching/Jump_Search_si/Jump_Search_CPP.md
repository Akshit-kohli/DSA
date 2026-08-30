# Jump Search in C++

## Definition & Identification
- **Definition:** Searches for a target element using the Jump Search strategy.
- **Pehchan (When to use):** Dependent on algorithm properties.

---

## Array Implementation

**Question:** How would you implement or utilize `Jump Search` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <cmath>

using namespace std;

void run_Jump_Search_Array() {
    vector<int> data = {1, 2, 4, 5, 9, 12, 15, 20};
    int target = 9;
    int n = data.size();
    int step = sqrt(n);
    int prev = 0;
    while (data[min(step, n) - 1] < target) {
        prev = step;
        step += sqrt(n);
        if (prev >= n) break;
    }
    bool found = false;
    while (prev < n && data[prev] <= target) {
        if (data[prev] == target) {
            found = true;
            break;
        }
        prev++;
    }
    if (found) cout << "Element found using Jump Search." << endl;
    else cout << "Element not found." << endl;
}

int main() {
    run_Jump_Search_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Jump Search` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Jump_Search_LinkedList() {
    // Jump Search is not typically used on lists in C++
    cout << "Jump Search not applicable to standard list." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Jump Search` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> 

using namespace std;

void run_Jump_Search_Tree() {
    // Jump Search is not applicable to trees
    cout << "Jump Search not applicable to trees." << endl;
}
```
