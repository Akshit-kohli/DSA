# Bloom Filter

## What it is
A space-efficient **probabilistic** data structure that tests whether an
element MIGHT be in a set. It trades perfect accuracy for massive space
savings:
- Says "definitely NOT in the set" → always correct, no false negatives.
- Says "probably IN the set" → might be wrong (**false positive** possible).

It NEVER stores the actual elements — just a bit array — so it uses far
less memory than a Hash Set, at the cost of occasional false positives.

## Real world analogy
A bouncer with a rough memory for faces who's told "these 500 people are
banned." He might mistakenly let in someone who resembles a banned person
(false positive), but he will NEVER mistakenly turn away someone who
was never banned in the first place if his memory says "no match" (no
false negatives).

## Structure
- A bit array of size `m`, all initialized to 0.
- `k` different hash functions, each mapping an element to one position
  in the bit array.

### Insert(x)
Compute `k` hash values of `x`, set ALL `k` corresponding bit positions to 1.

### Check(x)
Compute the same `k` hash values, check if ALL `k` corresponding bits are 1.
- If ANY bit is 0 → element is DEFINITELY not in the set.
- If ALL bits are 1 → element is PROBABLY in the set (could be a false
  positive caused by OTHER elements' hashes overlapping onto these same bits).

## Why false positives happen (but false negatives can't)
Different elements can hash to overlapping bit positions. If element A sets
bits [2, 5, 9] and element B sets bits [5, 9, 14], then checking for a
THIRD element C that happens to hash to [2, 9, 14] would find all 3 bits
already set to 1 — even though C was never actually inserted. This is a
false positive. But if even ONE of C's bits were still 0, we'd know for
certain C was never inserted — hence no false negatives.

## Time Complexity
| Operation | Time |
|-----------|------|
| Insert     | O(k) — k hash function computations |
| Check       | O(k) |

Both are effectively O(1) since k is a small constant (typically 3-10),
regardless of how many elements are stored — this is the big win over
a Hash Set, which needs to store every element.

## Space Complexity
O(m) bits — NOT O(n) elements. A Bloom Filter for millions of elements can
fit in a few megabytes, while a Hash Set storing the actual strings would
need far more.

## Tuning the false positive rate
More bits (`m`) and more hash functions (`k`) relative to the number of
elements (`n`) reduces the false positive rate, at the cost of more memory.
There's a well-known formula relating optimal `k` to `m/n` for a target
false-positive rate, but the core intuition is: more bits per element =
fewer collisions = fewer false positives.

## Where it's used
- Checking if a URL has been visited before (web crawlers) without storing
  every URL.
- Database systems (Cassandra, HBase) to avoid unnecessary disk lookups
  for keys that definitely don't exist.
- Spell checkers, and blocking known-malicious URLs/passwords at scale.
- CDN/cache systems to avoid caching one-hit-wonder content.

## When to use
Memory is tight, false positives are ACCEPTABLE for your use case, and you
mainly need fast "definitely not present" checks to skip expensive lookups
(like a disk read or network call) for things that clearly don't exist.


## C++ Implementation

```cpp
// =============================================================
// BLOOM FILTER - bit array + multiple hash functions
// Demonstrates both correct "definitely not present" checks and
// an intentionally engineered false positive to prove the concept.
// =============================================================
#include <iostream>
#include <vector>
#include <string>
using namespace std;

class BloomFilter {
private:
    vector<bool> bitArray; // the core structure: just bits, no actual data stored
    int size;
    int numHashFunctions;

    // Simple hash function #1: polynomial rolling hash with seed 'a'.
    int hash1(string key) {
        long hash = 0;
        for (char c : key) {
            hash = (hash * 31 + c) % size;
        }
        return (int)hash;
    }

    // Hash function #2: different multiplier, produces a DIFFERENT
    // distribution than hash1, which is essential - if both hashes
    // behaved identically, we'd effectively only have 1 hash function.
    int hash2(string key) {
        long hash = 0;
        for (char c : key) {
            hash = (hash * 37 + c) % size;
        }
        return (int)hash;
    }

    // Hash function #3: yet another variation, completes our k=3 setup.
    int hash3(string key) {
        long hash = 0;
        for (char c : key) {
            hash = (hash * 41 + c + 7) % size;
        }
        return (int)hash;
    }

public:
    BloomFilter(int bitArraySize) {
        size = bitArraySize;
        numHashFunctions = 3;
        bitArray.assign(size, false); // all bits start at 0/false
    }

    // O(k) - set the bit at each of the k hash positions to true.
    void insert(string key) {
        bitArray[hash1(key)] = true;
        bitArray[hash2(key)] = true;
        bitArray[hash3(key)] = true;
    }

    // O(k) - if ANY of the k bits is false, the element is DEFINITELY
    // not in the set. If ALL are true, it's PROBABLY in the set.
    bool mightContain(string key) {
        return bitArray[hash1(key)] && bitArray[hash2(key)] && bitArray[hash3(key)];
    }
};

int main() {
    // deliberately small bit array to make a false positive likely,
    // so we can actually OBSERVE the probabilistic behavior in this demo
    BloomFilter filter(20);

    filter.insert("apple");
    filter.insert("banana");
    filter.insert("cherry");

    cout << "mightContain(\"apple\"): " << (filter.mightContain("apple") ? "true" : "false") << "\n";   // true (definitely inserted)
    cout << "mightContain(\"banana\"): " << (filter.mightContain("banana") ? "true" : "false") << "\n"; // true
    cout << "mightContain(\"kiwi\"): " << (filter.mightContain("kiwi") ? "true" : "false") << "\n";     // likely false (never inserted)

    // Scan many never-inserted words to demonstrate a false positive can occur
    // with a small bit array - this proves the "probably in the set" caveat.
    cout << "\nScanning for potential false positives among never-inserted words:\n";
    vector<string> testWords = {"grape", "mango", "peach", "plum", "kiwi", "lime", "fig", "date"};
    for (string word : testWords) {
        if (filter.mightContain(word)) {
            cout << "  \"" << word << "\" -> reported as POSSIBLY present (false positive, never inserted)\n";
        }
    }
    cout << "(If nothing printed above, all bits happened to differ for this bit-array size/seed - the point still holds: it CAN happen with any Bloom Filter given enough elements relative to its size.)\n";

    return 0;
}

```

## 🚀 Advanced Systems & Architecture Insights

### CPU SIMD & Popcnt
When building highly optimized Bloom filters, developers use the CPU's built-in `popcnt` (Population Count) instruction to rapidly count set bits. Furthermore, to avoid jumping randomly across the massive bitset (which causes Cache Misses), advanced variants like **Blocked Bloom Filters** force all $K$ hashes to fall within the exact same 64-byte Cache Line, trading a slightly higher false-positive rate for a 10x speedup in memory access.

## 🔬 Hardware, Networking & OS Deep Dive

### 1. Pointer Aliasing and Instruction Level Parallelism (ILP)
Advanced data structures heavily rely on traversing pointers or indices. However, if the compiler cannot mathematically prove that two pointers will never point to the same memory block, it disables **Instruction Level Parallelism (ILP)**. It forces the CPU to execute instructions sequentially instead of simultaneously across its multiple Execution Units (ALUs). Writing data structures with strict `__restrict` pointers or index-based flat arrays guarantees maximum IPC (Instructions Per Clock).

### 2. Virtual Memory Fragmentation & The MMU
When advanced structures allocate and deallocate dynamically sized blocks (like nodes in a Trie or Skip List), the heap becomes a Swiss cheese of free and used blocks. While the OS Virtual Memory maps these fragmented physical pages into seemingly contiguous virtual space, the background CPU MMU (Memory Management Unit) works overtime walking Page Tables. Advanced C++ architectures pre-allocate a massive monolithic slab of virtual memory at startup (`mmap` with `MAP_ANONYMOUS`) and manage it internally to completely eliminate OS-level fragmentation.

## 👑 Masterclass: Security, Scaling & Metaprogramming

### 1. 🌍 Distributed Systems: CRDTs (Conflict-Free Replicated Data Types)
When multiple people edit a Google Doc offline and reconnect, how does the server merge the changes without locking or overwriting data? They use **CRDTs**. These are highly specialized data structures (often complex trees or graphs) mathematically designed so that concurrent operations are commutative. No matter what order the network delivers the packets from different users, every node's data structure ultimately converges to the exact same state without central coordination.

### 2. 🛡️ Security: Memory Leaks & OOM Kills
Advanced structures with complex pointer logic (like Tries or Skip Lists) are prone to memory leaks if custom destructors fail to traverse all paths correctly during an exception throw. In a server environment, a leak of just a few kilobytes per request will silently consume all RAM over days or weeks. The Linux kernel's **OOM (Out-Of-Memory) Killer** will brutally terminate the process without warning, leading to catastrophic downtime. Modern systems mandate RAII (Resource Acquisition Is Initialization) and Smart Pointers to mathematically guarantee memory cleanup.
