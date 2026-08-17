# Hash Table (Hash Map)

## What it is
A data structure that stores key-value pairs and gives near-instant lookup
by transforming a key into an array index using a **hash function**.

```
index = hashFunction(key) % tableSize
```

## Real world analogy
A library that assigns each book a shelf number based on its title's first
letter's position in the alphabet, instead of searching every shelf.

## The Collision Problem
Two different keys can hash to the SAME index (e.g. "abc" and "cba" might
both hash to index 4). This is called a **collision**, and every hash table
needs a strategy to deal with it.

### Collision Handling Strategies
1. **Chaining** — each index holds a linked list (or vector) of all key-value
   pairs that hashed there. On collision, just append to the list.
2. **Open Addressing** — on collision, probe for the next free slot.
   - Linear Probing: check index+1, index+2, ...
   - Quadratic Probing: check index+1², index+2², ...
   - Double Hashing: use a second hash function to decide the step size.

## Time Complexity
| Operation | Average Case | Worst Case (many collisions) |
|-----------|---------------|-------------------------------|
| Insert     | O(1)          | O(n)                          |
| Search     | O(1)          | O(n)                          |
| Delete     | O(1)          | O(n)                          |

Worst case happens when the hash function is bad and everything collides
into one bucket, degrading into a linked list scan.

## Load Factor
```
load factor = number of elements / table size
```
When load factor gets too high (commonly > 0.7), the table is **rehashed**
(resized bigger, all elements re-inserted) to keep operations close to O(1).

## Space Complexity
O(n)

## Where it's used
- Counting frequency of elements.
- Caching (memoization).
- Database indexing.
- Detecting duplicates.
- Implementing sets.
- Used internally in `std::unordered_map`.

## When to use
Whenever you need fast lookup/insert/delete by key and don't care about order.

## When NOT to use
- You need sorted order of keys → use a Tree-based map (like `std::map`,
  which is usually a Red-Black Tree, O(log n) but sorted).


## C++ Implementation

```cpp
// =============================================================
// HASH TABLE - Implemented from scratch using Chaining
// (each bucket is a linked list of key-value pairs)
// =============================================================
#include <iostream>
using namespace std;

struct HashNode {
    int key;
    int value;
    HashNode* next; // points to next node in the SAME bucket (collision chain)
};

class HashTable {
private:
    static const int TABLE_SIZE = 7; // small prime number, keeps distribution decent
    HashNode* table[TABLE_SIZE];      // array of bucket heads

    // Simple hash function: key modulo table size.
    // A prime table size + modulo gives reasonably even distribution.
    int hashFunction(int key) {
        return key % TABLE_SIZE;
    }

public:
    HashTable() {
        for (int i = 0; i < TABLE_SIZE; i++) {
            table[i] = nullptr; // every bucket starts empty
        }
    }

    // O(1) average — compute index, insert at head of that bucket's chain.
    // If key already exists, update its value instead of duplicating.
    void insert(int key, int value) {
        int index = hashFunction(key);
        HashNode* current = table[index];

        // check if key already exists in this bucket (collision chain)
        while (current != nullptr) {
            if (current->key == key) {
                current->value = value; // update existing
                return;
            }
            current = current->next;
        }

        // key not found, insert new node at head of the chain
        HashNode* newNode = new HashNode();
        newNode->key = key;
        newNode->value = value;
        newNode->next = table[index];
        table[index] = newNode;
    }

    // O(1) average, O(chain length) worst case if many collisions land here.
    int search(int key) {
        int index = hashFunction(key);
        HashNode* current = table[index];

        while (current != nullptr) {
            if (current->key == key) {
                return current->value;
            }
            current = current->next;
        }
        return -1; // not found
    }

    // O(1) average — find node in chain and unlink it.
    void remove(int key) {
        int index = hashFunction(key);
        HashNode* current = table[index];
        HashNode* prev = nullptr;

        while (current != nullptr && current->key != key) {
            prev = current;
            current = current->next;
        }

        if (current == nullptr) return; // key not found

        if (prev == nullptr) {
            table[index] = current->next; // deleting head of chain
        } else {
            prev->next = current->next; // bypass the node
        }
        delete current;
    }

    // Debug helper — shows the chain length at each bucket,
    // useful for visualizing collisions.
    void printTable() {
        for (int i = 0; i < TABLE_SIZE; i++) {
            cout << "Bucket " << i << ": ";
            HashNode* current = table[i];
            while (current != nullptr) {
                cout << "[" << current->key << ":" << current->value << "] -> ";
                current = current->next;
            }
            cout << "NULL\n";
        }
    }
};

int main() {
    HashTable ht;

    ht.insert(10, 100);
    ht.insert(20, 200);
    ht.insert(17, 170); // 17 % 7 == 3, may collide with another key
    ht.insert(3, 30);    // 3 % 7 == 3, WILL collide with 17 -> tests chaining

    ht.printTable();

    cout << "\nSearch key 17: " << ht.search(17) << "\n"; // 170
    cout << "Search key 99: " << ht.search(99) << "\n";   // -1 (not found)

    ht.remove(17);
    cout << "\nAfter removing key 17:\n";
    ht.printTable();

    return 0;
}

```

## 🚀 Advanced Systems & Architecture Insights

### 1. Separate Chaining vs Open Addressing
- **Separate Chaining (C++ `std::unordered_map`)**: Resolves collisions using linked lists. As discussed, linked lists destroy CPU cache locality. This makes standard C++ maps notoriously slow in performance-critical code.
- **Open Addressing (Linear Probing)**: Resolves collisions by finding the next empty slot in the contiguous array. Because it's a flat array, it leverages cache locality beautifully.

### 2. Google's Swiss Tables (Flat Hash Map)
Modern hyper-optimized hash tables (like Google's Abseil `flat_hash_map` or Rust's standard hash map) use advanced Open Addressing with **SIMD**. They keep a separate small metadata array of 1-byte "control bytes" (part of the hashes). The CPU can load 16 of these bytes into a SIMD register and check 16 slots simultaneously in a single clock cycle, making lookups blazing fast.

### 3. Cryptographic vs Non-Cryptographic Hashes
Never use MD5 or SHA for a standard Hash Table; they are thousands of times too slow. High-performance hash tables use Non-Cryptographic algorithms like **MurmurHash3**, **CityHash**, or **xxHash**, which are designed to process gigabytes of data per second while minimizing avalanche collisions. However, to prevent **Hash DoS attacks** (where an attacker feeds keys that deliberately collide to degrade your server to $O(N)$), web servers use randomized seeds (like `SipHash`).

## 🔬 Hardware, Networking & OS Deep Dive

### 1. Bit-Masking vs Modulo Arithmetic
To find a bucket, we usually do `hash % capacity`. However, integer division/modulo is one of the slowest operations on a CPU (taking 15-20 clock cycles, compared to 1 cycle for addition). 
**Low-Level Fix:** High-performance Hash Tables *force* the capacity to be a Power of 2 (e.g., 1024, 2048). This allows replacing the slow modulo with a hyper-fast Bitwise AND: `hash & (capacity - 1)`. This executes in 1 clock cycle on the ALU.

### 2. The Cache Line Padding Trick
In concurrent Hash Tables, an array of Mutexes (Lock Striping) is used to lock individual buckets. If two Mutexes sit next to each other, locking Bucket 0 will invalidate the cache line for Bucket 1 on other cores (False Sharing). Advanced architectures pad each Mutex with exactly 64 bytes of dead space so every lock sits on its own isolated L1 Cache line.

### 3. Distributed Hash Tables (DHT) & Consistent Hashing
In networking (e.g., AWS DynamoDB, Cassandra), hash tables span thousands of physical servers. A standard hash `hash(key) % num_servers` is catastrophic because if one server crashes, `num_servers` changes, invalidating 99% of the keys and bringing down the network. They use **Consistent Hashing**, visualizing the hash space as a ring, allowing graceful addition/removal of nodes without massive data reshuffling.

## 👑 Masterclass: Security, Scaling & Metaprogramming

### 1. 🛡️ Security: Algorithmic Complexity Attacks (Hash DoS)
If an attacker knows your hash function (e.g., MurmurHash without a seed), they can generate 100,000 unique string keys that they know will mathematically collide into the exact same bucket. 
When they send these as a JSON payload, your $O(1)$ Hash Table instantly degrades into an $O(N)$ linked list. Inserting those 100,000 keys takes $O(N^2)$ time, maxing out the CPU at 100% and crashing the server. 
*Defense:* Modern languages use randomized seeds (like `SipHash`) so the attacker cannot predict the bucket collisions.

### 2. 🌍 Distributed Systems: Consistent Hashing
If you have 10 Redis caching servers, and you hash `key % 10`, what happens when Server #3 crashes? Now you must do `key % 9`. This invalidates almost every single key, causing a catastrophic "Cache Miss Storm" that crushes your main database.
*Solution:* **Consistent Hashing**. Servers and Keys are both hashed onto a 360-degree mathematical ring. A key is stored on the first server encountered moving clockwise. If a server crashes, only its specific keys are remapped to the next server; the rest of the network remains untouched.

### 3. ⚙️ Compile-Time: Perfect Hashing (gperf)
If you have a fixed set of keys known at compile time (like C++ language keywords), you can use a Perfect Hash Generator (like `gperf`). It mathematically crafts a custom hash function guaranteed to have exactly **zero collisions**, creating an absolute $O(1)$ lookup table embedded directly into the binary.
