# C++ STL: `std::map` and `std::set` (BST Equivalents)

## What is it?
In C++, balanced Binary Search Trees (BST) are implemented as:
- **`std::map`**: A sorted collection of Key-Value pairs.
- **`std::set`**: A sorted collection of unique Keys.

*(If you need duplicates, you can use `std::multimap` and `std::multiset`.)*

## Behind the Scenes
Almost all modern C++ implementations use a **Red-Black Tree** under the hood for `std::map` and `std::set`.
- This is a self-balancing binary search tree. 
- Because it's a tree structure, every element is stored in its own node allocated on the heap (like a linked list). 
- Because it balances itself, operations like insert, find, and erase are guaranteed to be $O(\log N)$ in the worst case (unlike a plain BST which can degrade to $O(N)$).
- Memory-wise, there is an overhead for each node (storing the value, color bit, left pointer, right pointer, and parent pointer).

## When to use what?
- Use **`std::map`** or **`std::set`** when you need your data to be strictly **SORTED** at all times.
- If you just need fast $O(1)$ lookups and don't care about order, use `std::unordered_map` / `std::unordered_set` instead! They are much faster.
- Use `std::map` when you need to efficiently find the "closest" element (using `.lower_bound()` or `.upper_bound()`).

## Common Built-in Functions (`std::set` and `std::map`)
```cpp
#include <iostream>
#include <set>
#include <map>

int main() {
    // === std::set ===
    std::set<int> s;

    // 1. Insertion. O(log N).
    s.insert(30);
    s.insert(10);
    s.insert(20);
    // Elements are automatically sorted: 10, 20, 30

    // 2. Find. O(log N).
    if (s.find(20) != s.end()) {
        std::cout << "20 found!" << std::endl;
    }

    // 3. Lower Bound (First element >= given value). O(log N).
    auto it = s.lower_bound(15); 
    if (it != s.end()) std::cout << *it; // Prints 20

    // 4. Upper Bound (First element > given value). O(log N).
    auto it2 = s.upper_bound(20);
    if (it2 != s.end()) std::cout << *it2; // Prints 30

    // 5. Erase. O(log N).
    s.erase(20);

    // Iterating (Will be in sorted order!)
    for (int x : s) std::cout << x << " "; // 10 30


    // === std::map ===
    std::map<int, std::string> m;
    m[3] = "Three";
    m[1] = "One";
    m[2] = "Two";
    
    // Automatically sorted by key: 1->"One", 2->"Two", 3->"Three"
    // Iterating:
    for (auto const& pair : m) {
        std::cout << pair.first << " : " << pair.second << "\n";
    }

    return 0;
}
```
