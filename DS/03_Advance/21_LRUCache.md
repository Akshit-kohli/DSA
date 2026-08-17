# LRU Cache (Least Recently Used)

## What it is
A fixed-capacity cache structure that evicts the **Least Recently Used**
item when it's full and a new item needs to be inserted. It's a genuine
standalone structure formed by COMBINING two simpler ones:
- A **Hash Map** for O(1) key lookup.
- A **Doubly Linked List** for O(1) reordering (moving an item to "most
  recently used" position) and O(1) eviction (removing from the tail).

Neither structure alone gives O(1) for both "find by key" AND "track usage
recency" — the combination is what makes it work.

## Real world analogy
A small desk with room for only 5 books. Every time you use a book, you
put it back on TOP of the pile instead of its original spot. When the desk
is full and you need a new book, you remove whichever book is at the
BOTTOM of the pile (least recently touched).

## Why Hash Map alone isn't enough
A Hash Map gives O(1) lookup, but has no built-in concept of "which key was
used least recently" — finding that would require scanning all entries,
O(n), for every eviction.

## Why Doubly Linked List alone isn't enough
A Doubly Linked List can track recency order easily (move node to front on
access), but FINDING a specific key's node to move it would be O(n) without
some way to jump straight to that node.

## The Combination
- Hash Map: `key -> pointer to that key's node in the linked list`
- Doubly Linked List: nodes ordered from Most Recently Used (head) to
  Least Recently Used (tail).

### get(key)
1. Look up node via Hash Map — O(1).
2. Move that node to the HEAD of the linked list (mark as most recently used) — O(1), since we have a direct pointer, no traversal needed thanks to the doubly-linked structure.

### put(key, value)
1. If key exists, update value and move node to head — O(1).
2. If key doesn't exist and cache is full, remove the TAIL node (least
   recently used) from both the list AND the hash map — O(1).
3. Insert new node at head, add to hash map — O(1).

## Time Complexity
| Operation | Time |
|-----------|------|
| get         | O(1) |
| put          | O(1) |

## Space Complexity
O(capacity)

## Where it's used
- CPU/OS page replacement policies.
- Database query result caching.
- Browser cache eviction.
- CDN edge caching.
- Any fixed-memory cache where you want to keep "hot" data and evict "cold" data automatically.

## When to use
You need a cache with a hard memory/size limit, and want to automatically
keep the most relevantly-used data without manually managing eviction logic.


## C++ Implementation

```cpp
// =============================================================
// LRU CACHE - HashMap + Doubly Linked List, O(1) get and put
// =============================================================
#include <iostream>
#include <unordered_map>
using namespace std;

struct DLLNode {
    int key;
    int value;
    DLLNode* prev;
    DLLNode* next;

    DLLNode(int k, int v) {
        key = k;
        value = v;
        prev = nullptr;
        next = nullptr;
    }
};

class LRUCache {
private:
    int capacity;
    unordered_map<int, DLLNode*> cache; // key -> direct pointer to its node
    DLLNode* head; // dummy head, head->next = MOST recently used real node
    DLLNode* tail; // dummy tail, tail->prev = LEAST recently used real node

    // Unhooks a node from its current position in the list. O(1) because
    // we have direct prev/next pointers, no traversal needed.
    void removeNode(DLLNode* node) {
        node->prev->next = node->next;
        node->next->prev = node->prev;
    }

    // Inserts a node right after the dummy head (making it "most recently used").
    void insertAtHead(DLLNode* node) {
        node->next = head->next;
        node->prev = head;
        head->next->prev = node;
        head->next = node;
    }

public:
    LRUCache(int cap) {
        capacity = cap;
        head = new DLLNode(-1, -1); // dummy nodes simplify edge cases
        tail = new DLLNode(-1, -1); // (no need for null-checks at boundaries)
        head->next = tail;
        tail->prev = head;
    }

    // O(1) - hash map gives direct access, then we just re-splice pointers.
    int get(int key) {
        if (cache.find(key) == cache.end()) {
            return -1; // not found
        }

        DLLNode* node = cache[key];
        removeNode(node);     // take it out of its current position
        insertAtHead(node);   // put it back at the front (most recently used)

        return node->value;
    }

    // O(1) - same pointer-splicing trick, plus eviction if at capacity.
    void put(int key, int value) {
        if (cache.find(key) != cache.end()) {
            // key exists: update value, refresh its recency
            DLLNode* node = cache[key];
            node->value = value;
            removeNode(node);
            insertAtHead(node);
            return;
        }

        if ((int)cache.size() == capacity) {
            // evict the LEAST recently used node (right before dummy tail)
            DLLNode* lru = tail->prev;
            removeNode(lru);
            cache.erase(lru->key);
            delete lru;
        }

        DLLNode* newNode = new DLLNode(key, value);
        insertAtHead(newNode);
        cache[key] = newNode;
    }

    void printCacheOrder() {
        cout << "Cache (most -> least recently used): ";
        DLLNode* current = head->next;
        while (current != tail) {
            cout << "[" << current->key << ":" << current->value << "] ";
            current = current->next;
        }
        cout << "\n";
    }
};

int main() {
    LRUCache lru(3); // capacity 3

    lru.put(1, 100);
    lru.put(2, 200);
    lru.put(3, 300);
    lru.printCacheOrder(); // [3:300] [2:200] [1:100]

    lru.get(1); // accessing key 1 moves it to most-recently-used
    lru.printCacheOrder(); // [1:100] [3:300] [2:200]

    lru.put(4, 400); // cache full, evicts key 2 (least recently used)
    lru.printCacheOrder(); // [4:400] [1:100] [3:300]

    cout << "get(2): " << lru.get(2) << "\n"; // -1, evicted earlier
    cout << "get(3): " << lru.get(3) << "\n"; // 300, still present

    return 0;
}

```

## 🚀 Advanced Systems & Architecture Insights

### 1. Concurrent LRU Caches & Lock Contention
In real-world backend systems (like Memcached or Redis), a single LRU cache is accessed by hundreds of threads simultaneously. If you put a single `std::mutex` around the Map and the Doubly-Linked List, it creates a massive bottleneck.
**Solution:** Database engineers use **Sharded LRU Caches**. Instead of one big cache, they create an array of 16 or 64 smaller LRU Caches, each with its own lock. You hash the key, modulo the number of shards, and only lock that specific shard. This drastically reduces lock contention.

### 2. The ARC Algorithm (Adaptive Replacement Cache)
Standard LRU is terrible for "Scan Resistance" (e.g., if a user does a massive database backup, it streams millions of one-time-use rows through the cache, evicting all your genuinely hot data). Modern systems use ARC or W-TinyLFU, which maintain separate queues for "Frequently Used" vs "Recently Used" data, dynamically adjusting their sizes to protect hot data from sequential scans.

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
