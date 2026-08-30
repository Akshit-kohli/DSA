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

using namespace std;

void run_Sieve_of_Eratosthenes_Array() {
    int n = 50;
    vector<bool> is_prime(n + 1, true);
    is_prime[0] = is_prime[1] = false;
    
    for (int p = 2; p * p <= n; p++) {
        if (is_prime[p]) {
            for (int i = p * p; i <= n; i += p)
                is_prime[i] = false;
        }
    }
    
    cout << "Primes in Array up to " << n << ": ";
    for (int p = 2; p <= n; p++) {
        if (is_prime[p]) cout << p << " ";
    }
    cout << endl;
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
#include <vector>

using namespace std;

void run_Sieve_of_Eratosthenes_LinkedList() {
    int n = 50;
    vector<bool> is_prime(n + 1, true);
    is_prime[0] = is_prime[1] = false;
    
    for (int p = 2; p * p <= n; p++) {
        if (is_prime[p]) {
            for (int i = p * p; i <= n; i += p)
                is_prime[i] = false;
        }
    }
    
    list<int> primeList;
    for (int p = 2; p <= n; p++) {
        if (is_prime[p]) primeList.push_back(p);
    }
    
    cout << "Primes in Linked List: ";
    for (int p : primeList) cout << p << " ";
    cout << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Sieve of Eratosthenes` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set>
#include <vector>

using namespace std;

void run_Sieve_of_Eratosthenes_Tree() {
    int n = 50;
    vector<bool> is_prime(n + 1, true);
    is_prime[0] = is_prime[1] = false;
    
    for (int p = 2; p * p <= n; p++) {
        if (is_prime[p]) {
            for (int i = p * p; i <= n; i += p)
                is_prime[i] = false;
        }
    }
    
    set<int> primeTree;
    for (int p = 2; p <= n; p++) {
        if (is_prime[p]) primeTree.insert(p);
    }
    
    cout << "Primes in Tree: ";
    for (int p : primeTree) cout << p << " ";
    cout << endl;
}
```
