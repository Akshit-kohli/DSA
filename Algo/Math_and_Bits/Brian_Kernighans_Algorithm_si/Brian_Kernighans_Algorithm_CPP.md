# Brian Kernighans Algorithm in C++

## Definition & Identification
- **Definition:** Counts the number of set bits (1s) in a binary representation.
- **Pehchan (When to use):** Bit manipulation; finding parity; counting bits efficiently.

---

## Array Implementation

**Question:** How would you implement or utilize `Brian Kernighans Algorithm` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <bit>

using namespace std;

void run_Brian_Kernighans_Algorithm_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    cout << "Set bits for each element in the Array:\n";
    for (int num : data) {
        // C++ manual Brian Kernighan:
        int count = 0, n = num;
        while (n) {
            n &= (n - 1);
            count++;
        }
        cout << num << ": " << count << " bits\n";
    }
}

int main() {
    run_Brian_Kernighans_Algorithm_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Brian Kernighans Algorithm` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>

using namespace std;

void run_Brian_Kernighans_Algorithm_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    cout << "Set bits for each element in the Linked List:\n";
    for (int num : dataList) {
        int count = 0;
        int n = num;
        while (n) {
            n &= (n - 1);
            count++;
        }
        cout << num << ": " << count << " bits\n";
    }
}
```

## Tree Implementation

**Question:** Demonstrate `Brian Kernighans Algorithm` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set>

using namespace std;

void run_Brian_Kernighans_Algorithm_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5};
    cout << "Set bits for each element in the Tree:\n";
    for (int num : dataTree) {
        int count = 0;
        int n = num;
        while (n) {
            n &= (n - 1);
            count++;
        }
        cout << num << ": " << count << " bits\n";
    }
}
```
