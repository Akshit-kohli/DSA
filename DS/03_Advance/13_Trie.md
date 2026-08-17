# Trie (Prefix Tree)

## What it is
A tree specialized for storing strings, where each path from root to a node
represents a **prefix**, and each edge represents a single character.
Common prefixes between words share the same path, saving space and making
prefix-based search extremely fast.

## Real world analogy
An autocomplete/predictive text system. Typing "ca" narrows things down to
a branch of the tree containing "cat", "car", "cake" — you don't search the
whole dictionary, you just walk down the "c" -> "a" branch.

## Structure
Each node contains:
- An array (or map) of children — one slot per possible character
  (commonly 26 for lowercase English letters).
- A boolean flag `isEndOfWord` marking whether a complete word ends here.

```
Inserting "cat", "car", "dog":

        root
       /    \
      c      d
      |      |
      a      o
     / \      \
    t   r      g
    *   *      *
   (isEndOfWord = true at t, r, g)
```

## Core Operations
1. **Insert(word)** — walk/create nodes character by character.
2. **Search(word)** — walk the path; word exists only if path exists AND
   the final node's `isEndOfWord` is true.
3. **StartsWith(prefix)** — walk the path; prefix exists if the path exists
   (don't care about `isEndOfWord`).

## Time Complexity
| Operation | Time | Notes |
|-----------|------|-------|
| Insert     | O(L) | L = length of the word |
| Search      | O(L)| independent of how many words are stored! |
| StartsWith   | O(L) | |

This is the big advantage over a Hash Set of strings: a Trie's search time
depends only on word LENGTH, not on how many words total are stored, and it
supports prefix queries which a hash set fundamentally cannot do efficiently.

## Space Complexity
O(ALPHABET_SIZE × N × L) worst case — can be memory-heavy if strings share
few common prefixes, but very efficient when they share a lot.

## Where it's used
- Autocomplete / typeahead search.
- Spell checkers.
- IP routing (longest prefix matching).
- Dictionary word games (Boggle, Scrabble solvers).

## When to use
Anytime you need prefix-based operations on a set of strings — searching,
autocomplete, or checking how many words share a prefix.


## C++ Implementation

```cpp
// =============================================================
// TRIE (Prefix Tree) - insert, search, startsWith
// Using a fixed-size array of 26 children (lowercase a-z only)
// =============================================================
#include <iostream>
using namespace std;

class TrieNode {
public:
    TrieNode* children[26]; // one slot per letter a-z
    bool isEndOfWord;

    TrieNode() {
        isEndOfWord = false;
        for (int i = 0; i < 26; i++) {
            children[i] = nullptr; // no children yet
        }
    }
};

class Trie {
private:
    TrieNode* root;

public:
    Trie() {
        root = new TrieNode(); // root represents an empty prefix ""
    }

    // O(L) where L = word length. Walk down, creating nodes as needed.
    void insert(string word) {
        TrieNode* current = root;

        for (char c : word) {
            int index = c - 'a'; // map 'a'-'z' to 0-25

            if (current->children[index] == nullptr) {
                current->children[index] = new TrieNode(); // create path if missing
            }
            current = current->children[index]; // move down to that child
        }

        current->isEndOfWord = true; // mark the final node as a complete word
    }

    // O(L). Word exists only if the ENTIRE path exists AND the last
    // node is explicitly marked as end-of-word (not just a prefix of something else).
    bool search(string word) {
        TrieNode* current = root;

        for (char c : word) {
            int index = c - 'a';
            if (current->children[index] == nullptr) {
                return false; // path breaks, word doesn't exist
            }
            current = current->children[index];
        }

        return current->isEndOfWord; // must be a COMPLETE word, not just a prefix
    }

    // O(L). Same as search, but we don't care about isEndOfWord —
    // we only care whether the path exists at all.
    bool startsWith(string prefix) {
        TrieNode* current = root;

        for (char c : prefix) {
            int index = c - 'a';
            if (current->children[index] == nullptr) {
                return false;
            }
            current = current->children[index];
        }

        return true; // path exists, so this prefix is valid
    }
};

int main() {
    Trie trie;

    trie.insert("cat");
    trie.insert("car");
    trie.insert("dog");
    trie.insert("dodge");

    cout << "search('cat'): " << (trie.search("cat") ? "true" : "false") << "\n";   // true
    cout << "search('ca'): " << (trie.search("ca") ? "true" : "false") << "\n";     // false, "ca" not inserted as a full word
    cout << "startsWith('ca'): " << (trie.startsWith("ca") ? "true" : "false") << "\n"; // true, "cat"/"car" share prefix "ca"
    cout << "search('dodge'): " << (trie.search("dodge") ? "true" : "false") << "\n"; // true
    cout << "startsWith('do'): " << (trie.startsWith("do") ? "true" : "false") << "\n"; // true
    cout << "startsWith('xyz'): " << (trie.startsWith("xyz") ? "true" : "false") << "\n"; // false

    return 0;
}

```

## 🚀 Advanced Systems & Architecture Insights

### Cache Explosions
Standard Tries are notorious for absolutely destroying CPU Cache. Because every character jump is a pointer dereference to a new heap allocation, looking up a 10-character string causes 10 consecutive L1 cache misses. 
Advanced implementations use **Radix Trees (Patricia Tries)** to compress single-child nodes into strings, or **Double-Array Tries** which pack the entire Trie into two 1D integer arrays for O(1) transitions without pointer overhead.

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
