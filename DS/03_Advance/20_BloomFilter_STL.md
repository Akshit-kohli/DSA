# C++ Implementation: Bloom Filter

## Is there a built-in STL?
**No.** There is no built-in Bloom Filter in C++.

## How do we use C++ STL to build it?
A Bloom Filter is fundamentally a massive array of bits. 
C++ provides exactly what we need for this: **`std::bitset`** (or `std::vector<bool>`).

- **`std::bitset<N>`**: If the size $N$ is known at compile time, `std::bitset` is an extremely fast, stack-allocated array of bits. It packs 8 boolean flags into a single byte of memory.
- **`std::vector<bool>`**: If the size needs to be dynamic at runtime. Interestingly, `std::vector<bool>` is a special template specialization in C++ that also compresses the booleans (8 bits per byte), unlike normal vectors!

You will also need the **`std::hash`** object from `<functional>` to act as your hash functions (or you can write your own).

## Behind the Scenes
When an item is inserted, you pass the item through $K$ different hash functions. Each hash function gives an index, and you flip the bit at that index to `1` (true). 
When checking if an item exists, if *any* of those $K$ bits are `0`, the item is definitely not in the set. If they are all `1`, it is *probably* in the set (false positives are possible).

## Standard C++ Blueprint
```cpp
#include <iostream>
#include <vector>
#include <string>
#include <functional> // For std::hash

class BloomFilter {
    std::vector<bool> bits;
    int size;

    // Simple custom hash functions created by varying a seed
    size_t hash1(const std::string& s) { return std::hash<std::string>{}(s) % size; }
    size_t hash2(const std::string& s) { return std::hash<std::string>{}(s + "salt1") % size; }
    size_t hash3(const std::string& s) { return std::hash<std::string>{}(s + "salt2") % size; }

public:
    BloomFilter(int n) {
        size = n;
        bits.assign(size, false);
    }

    void insert(const std::string& item) {
        bits[hash1(item)] = true;
        bits[hash2(item)] = true;
        bits[hash3(item)] = true;
    }

    bool mightExist(const std::string& item) {
        // If ANY bit is false, it's definitely not here.
        if (!bits[hash1(item)] || !bits[hash2(item)] || !bits[hash3(item)]) {
            return false;
        }
        return true; // "Probably" here
    }
};
```
