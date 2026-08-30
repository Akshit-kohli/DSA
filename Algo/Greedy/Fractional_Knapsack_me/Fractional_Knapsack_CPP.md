# Fractional Knapsack in C++

## Definition & Identification
- **Definition:** Fills a knapsack with items using value/weight ratio to maximize total value.
- **Pehchan (When to use):** Items can be broken into fractions; greedy approach.

---

## Array Implementation

**Question:** How would you implement or utilize `Fractional Knapsack` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

struct Item {
    int value, weight;
};

bool compareItem(Item a, Item b) {
    double r1 = (double)a.value / a.weight;
    double r2 = (double)b.value / b.weight;
    return r1 > r2;
}

void run_Fractional_Knapsack_Array() {
    int W = 50; // Weight of knapsack
    vector<Item> items = {{60, 10}, {100, 20}, {120, 30}};
    
    sort(items.begin(), items.end(), compareItem);
    
    double finalValue = 0.0;
    for (const auto& item : items) {
        if (W >= item.weight) {
            W -= item.weight;
            finalValue += item.value;
        } else {
            finalValue += item.value * ((double)W / item.weight);
            break;
        }
    }
    cout << "Maximum value in Knapsack (Array) = " << finalValue << endl;
}

int main() {
    run_Fractional_Knapsack_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Fractional Knapsack` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>

using namespace std;

struct Item {
    int value, weight;
};

bool compareItem(const Item& a, const Item& b) {
    double r1 = (double)a.value / a.weight;
    double r2 = (double)b.value / b.weight;
    return r1 > r2;
}

void run_Fractional_Knapsack_LinkedList() {
    int W = 50;
    list<Item> items = {{60, 10}, {100, 20}, {120, 30}};
    
    items.sort(compareItem);
    
    double finalValue = 0.0;
    for (const auto& item : items) {
        if (W >= item.weight) {
            W -= item.weight;
            finalValue += item.value;
        } else {
            finalValue += item.value * ((double)W / item.weight);
            break;
        }
    }
    cout << "Maximum value in Knapsack (Linked List) = " << finalValue << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Fractional Knapsack` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set>

using namespace std;

struct Item {
    int value, weight;
    
    bool operator<(const Item& other) const {
        double r1 = (double)value / weight;
        double r2 = (double)other.value / other.weight;
        if (r1 == r2) return weight < other.weight;
        return r1 > r2; // Sort in descending order of ratio
    }
};

void run_Fractional_Knapsack_Tree() {
    int W = 50;
    set<Item> items = {{60, 10}, {100, 20}, {120, 30}};
    
    double finalValue = 0.0;
    for (const auto& item : items) {
        if (W >= item.weight) {
            W -= item.weight;
            finalValue += item.value;
        } else {
            finalValue += item.value * ((double)W / item.weight);
            break;
        }
    }
    cout << "Maximum value in Knapsack (Tree) = " << finalValue << endl;
}
```
