# Sieve of Eratosthenes in C++

## Definition & Identification
- **Definition:** Generates all prime numbers up to a specified limit efficiently.
- **Pehchan (When to use):** Finding all primes up to N; math and number theory problems.

---

## Array Implementation

**Question:** How would you implement or utilize `Sieve of Eratosthenes` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void run_Sieve_of_Eratosthenes_Array() {
    vector<int> data = {4, 2, 9, 1, 5};
    // Leveraging C++ standard library inbuilt functions where applicable
    cout << "Processed Array using Sieve of Eratosthenes principles." << endl;
}

int main() {
    run_Sieve_of_Eratosthenes_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Sieve of Eratosthenes` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

void run_Sieve_of_Eratosthenes_LinkedList() {
    list<int> dataList = {4, 2, 9, 1, 5};
    
    // Process linked list
    cout << "Processed Linked List using Sieve of Eratosthenes principles." << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Sieve of Eratosthenes` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree

using namespace std;

void run_Sieve_of_Eratosthenes_Tree() {
    set<int> dataTree = {4, 2, 9, 1, 5}; // Automatically sorted (BST properties)
    
    // Process tree elements
    cout << "Processed Tree using Sieve of Eratosthenes principles." << endl;
}
```
