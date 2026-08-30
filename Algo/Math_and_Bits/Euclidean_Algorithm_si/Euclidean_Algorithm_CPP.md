# Euclidean Algorithm in C++

## Definition & Identification
- **Definition:** Computes the Greatest Common Divisor (GCD) of two numbers.
- **Pehchan (When to use):** Finding GCD or LCM of numbers; fraction simplification.

---

## Array Implementation

**Question:** How would you implement or utilize `Euclidean Algorithm` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <numeric>

using namespace std;

void run_Euclidean_Algorithm_Array() {
    vector<int> data = {24, 36, 48, 60};
    if (data.empty()) return;
    
    // Leveraging C++ standard library inbuilt function std::gcd
    int array_gcd = data[0];
    for (size_t i = 1; i < data.size(); ++i) {
        array_gcd = std::gcd(array_gcd, data[i]);
    }
    cout << "GCD of Array elements is: " << array_gcd << endl;
}

int main() {
    run_Euclidean_Algorithm_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Euclidean Algorithm` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <numeric>

using namespace std;

void run_Euclidean_Algorithm_LinkedList() {
    list<int> dataList = {24, 36, 48, 60};
    if (dataList.empty()) return;
    
    int list_gcd = dataList.front();
    for (int num : dataList) {
        list_gcd = std::gcd(list_gcd, num);
    }
    cout << "GCD of Linked List elements is: " << list_gcd << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Euclidean Algorithm` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set>
#include <numeric>

using namespace std;

void run_Euclidean_Algorithm_Tree() {
    set<int> dataTree = {24, 36, 48, 60}; 
    if (dataTree.empty()) return;
    
    int tree_gcd = *dataTree.begin();
    for (int num : dataTree) {
        tree_gcd = std::gcd(tree_gcd, num);
    }
    cout << "GCD of Tree elements is: " << tree_gcd << endl;
}
```
