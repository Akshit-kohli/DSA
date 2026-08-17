# DSA + OOPs — C++ Reference

Two completely separate groups, each with a `.md` explanation and a fully
commented, compiled-and-tested `.cpp` implementation per topic.

## 📁 Data Structures (`01_Simple`, `02_Medium`, `03_Advance`)

### Simple
| # | Topic | Files |
|---|-------|-------|
| 1 | Array | `01_Simple/01_Array.md` / `.cpp` |
| 2 | Linked List (singly, doubly, circular) | `01_Simple/02_LinkedList.md` / `.cpp` |
| 3 | Stack (array + linked list based) | `01_Simple/03_Stack.md` / `.cpp` |
| 4 | Queue (circular + priority) | `01_Simple/04_Queue.md` / `.cpp` |

### Medium
| # | Topic | Files |
|---|-------|-------|
| 5 | Hash Table (chaining) | `02_Medium/05_HashTable.md` / `.cpp` |
| 6 | Binary Tree (traversals) | `02_Medium/06_BinaryTree.md` / `.cpp` |
| 7 | Binary Search Tree | `02_Medium/07_BST.md` / `.cpp` |
| 8 | Heap (Min-Heap) | `02_Medium/08_Heap.md` / `.cpp` |
| 9 | Graph (BFS + DFS) | `02_Medium/09_Graph.md` / `.cpp` |
| 10 | Priority Queue (heap-based, proper O(log n)) | `02_Medium/10_PriorityQueue.md` / `.cpp` |

### Advance
| # | Topic | Files |
|---|-------|-------|
| 10 | AVL Tree (self-balancing) | `03_Advance/10_AVLTree.md` / `.cpp` |
| 11 | Segment Tree | `03_Advance/11_SegmentTree.md` / `.cpp` |
| 12 | Fenwick Tree (BIT) | `03_Advance/12_FenwickTree.md` / `.cpp` |
| 13 | Trie (Prefix Tree) | `03_Advance/13_Trie.md` / `.cpp` |
| 14 | Disjoint Set (Union-Find) | `03_Advance/14_DisjointSet.md` / `.cpp` |
| 15 | Red-Black Tree (concept + demo) | `03_Advance/15_RedBlackTree.md` / `.cpp` |
| 16 | Suffix Array (+ Suffix Tree concept) | `03_Advance/16_SuffixArray.md` / `.cpp` |
| 17 | B-Tree | `03_Advance/17_BTree.md` / `.cpp` |
| 18 | Skip List | `03_Advance/18_SkipList.md` / `.cpp` |
| 19 | Sparse Table | `03_Advance/19_SparseTable.md` / `.cpp` |
| 20 | Bloom Filter | `03_Advance/20_BloomFilter.md` / `.cpp` |
| 21 | LRU Cache (HashMap + Doubly Linked List) | `03_Advance/21_LRUCache.md` / `.cpp` |
| 22 | Treap (Tree + Heap) | `03_Advance/22_Treap.md` / `.cpp` |
| 23 | K-D Tree | `03_Advance/23_KDTree.md` / `.cpp` |

## 📁 OOPs (`04_OOPs`) — separate group entirely
| Topic | Files |
|-------|-------|
| Classes, Encapsulation, Abstraction, Inheritance, Polymorphism, Constructors/Destructors, Copy Constructor, `this`, Virtual functions + Virtual Destructor, Friend function, Static members, Operator Overloading | `04_OOPs/OOPS.md` / `04_OOPs/OOPS.cpp` |

## How to compile any file
```bash
g++ -std=c++17 -o output filename.cpp
./output
```
All 25 `.cpp` files in this folder have been compiled and tested — zero
errors, zero warnings.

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
