# C++ STL: `std::unordered_map` and `std::unordered_set`

## What is it?
In C++, hash tables are implemented as:
- **`std::unordered_map`**: A collection of Key-Value pairs (e.g., mapping a string Name to an integer Age).
- **`std::unordered_set`**: A collection of unique Keys (e.g., keeping track of seen numbers).

*Note: The "unordered" part of the name exists because `std::map` and `std::set` were already taken by balanced BST implementations!*

## Behind the Scenes
They use an array of "buckets". When you insert a key, a **Hash Function** calculates an integer hash of the key, which determines the bucket index. 
- If multiple keys map to the same bucket (a **collision**), C++ typically resolves it using "Chaining"—it stores a linked list of elements at that bucket.
- As the map grows and the "load factor" (number of elements / number of buckets) exceeds a threshold (usually 1.0), it automatically triggers a **rehash**: allocating a bigger array of buckets and moving everything over. This is similar to how a `std::vector` resizes.

## When to use what?
- Use **`std::unordered_map`** when you need $O(1)$ lookup time for key-value relationships. (e.g., Frequency counting, caching results, finding two numbers that sum to a target).
- Use **`std::unordered_set`** when you only need to know "Does this element exist?" or "Keep only unique elements", and you don't care about the order.

## Common Built-in Functions (`std::unordered_map`)
```cpp
#include <iostream>
#include <unordered_map>
#include <string>

int main() {
    std::unordered_map<std::string, int> ages;

    // 1. Insertion. O(1) amortized.
    ages["Alice"] = 25; // If Alice exists, update. Else, insert.
    ages.insert({"Bob", 30}); 

    // 2. Access / Lookup. O(1).
    int aliceAge = ages["Alice"]; // Returns 25. 
    // WARNING: If you do ages["Charlie"] and Charlie doesn't exist, 
    // it will implicitly CREATE Charlie with a default value (0)!

    // 3. Safe Lookup using count() or find()
    if (ages.count("Charlie") > 0) { // count returns 1 if present, 0 if not
        std::cout << "Charlie exists!" << std::endl;
    }

    auto it = ages.find("Bob"); // Returns an iterator
    if (it != ages.end()) {     // If it == ages.end(), it wasn't found
        std::cout << "Bob's age is " << it->second << std::endl;
    }

    // 4. Erase by key. O(1).
    ages.erase("Alice");

    // 5. size() & empty()
    int s = ages.size();
    bool e = ages.empty();

    // 6. Iterating (Order is RANDOM / UNPREDICTABLE)
    for (auto const& pair : ages) {
        std::cout << pair.first << ": " << pair.second << std::endl;
    }

    return 0;
}
```

## Extra: `std::unordered_set` basics
```cpp
#include <unordered_set>

std::unordered_set<int> seen;
seen.insert(10);
seen.insert(10); // Does nothing, 10 is already there

if (seen.count(10)) {
    // 10 is present!
}
seen.erase(10);
```
