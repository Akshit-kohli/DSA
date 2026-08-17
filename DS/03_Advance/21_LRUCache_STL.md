# C++ Implementation: LRU Cache

## Is there a built-in STL?
**No.** There is no `std::lru_cache` in C++. 

## How do we use C++ STL to build it?
An LRU (Least Recently Used) cache requires two things:
1. $O(1)$ fast lookups (to find if a key is in the cache). -> We use **`std::unordered_map`**.
2. $O(1)$ fast insertions and deletions (to move the most recently used item to the "front", and delete the oldest item from the "back"). -> We use **`std::list`** (Doubly Linked List).

By combining these two STL containers, we get an efficient LRU cache.

## Behind the Scenes
- The `std::list` stores the Key-Value pairs. The most recently used items are kept at the front, and the least recently used fall to the back.
- The `std::unordered_map` maps a `Key` directly to a **List Iterator** (`std::list::iterator`).
- When we need to access an item, the map gives us the exact memory location (iterator) in the linked list in $O(1)$ time. We then tell the list to move that node to the front using `list::splice()` (which is also $O(1)$).

## Standard C++ Implementation
```cpp
#include <iostream>
#include <unordered_map>
#include <list>

class LRUCache {
private:
    int capacity;
    // List stores pairs of (key, value)
    std::list<std::pair<int, int>> cacheList;
    // Map stores (key, iterator to list node)
    std::unordered_map<int, std::list<std::pair<int, int>>::iterator> cacheMap;

public:
    LRUCache(int cap) : capacity(cap) {}

    int get(int key) {
        if (cacheMap.find(key) == cacheMap.end()) {
            return -1; // Not found
        }
        
        // Move the accessed node to the FRONT of the list (Most Recently Used)
        // std::list::splice takes a node from somewhere in the list and moves it in O(1)
        cacheList.splice(cacheList.begin(), cacheList, cacheMap[key]);
        
        return cacheMap[key]->second;
    }

    void put(int key, int value) {
        if (cacheMap.find(key) != cacheMap.end()) {
            // If it exists, update value and move to front
            cacheMap[key]->second = value;
            cacheList.splice(cacheList.begin(), cacheList, cacheMap[key]);
            return;
        }

        // If at capacity, remove the Least Recently Used (at the back of the list)
        if (cacheList.size() == capacity) {
            int lruKey = cacheList.back().first;
            cacheList.pop_back();
            cacheMap.erase(lruKey);
        }

        // Insert new item at the front
        cacheList.push_front({key, value});
        cacheMap[key] = cacheList.begin();
    }
};
```
