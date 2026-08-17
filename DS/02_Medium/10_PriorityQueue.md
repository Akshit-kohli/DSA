# Priority Queue (Heap-based)

## What it is
A queue where each element has a **priority**, and the element with the
highest (or lowest) priority is always served first — NOT the oldest one
like a regular FIFO queue.

This is the PROPER implementation. The `SimplePriorityQueue` shown inside
`04_Queue.cpp` used an unsorted array purely to explain the CONCEPT — it
was O(n) per operation. A real Priority Queue is built on top of a **Heap**
(see `08_Heap.md`), giving O(log n) insert and extract instead.

## Real world analogy
A hospital emergency room using a Max-Heap: the most critical patient is
always treated next, regardless of who arrived first. A regular queue would
treat people strictly by arrival order — a priority queue overrides that
based on urgency.

## Why build it on a Heap, not a sorted array/list?
| Approach | Insert | Extract Highest Priority |
|-----------|---------|------------------------------|
| Unsorted array/list | O(1) | O(n) — must scan everything |
| Sorted array/list     | O(n) — must shift to insert in order | O(1) |
| **Heap (this file)**    | **O(log n)** | **O(log n)** |

A Heap gives the best BALANCE between insert and extract cost — neither
operation is pushed to O(n), unlike the two naive approaches above.

## Core Operations
- `push(value, priority)` — insert, then bubble up to restore heap order.
- `pop()` — remove the top (highest priority), move last element to top,
  bubble down to restore heap order.
- `top()` — peek at the highest-priority element, O(1).

## Time Complexity
| Operation | Time |
|-----------|------|
| push       | O(log n) |
| pop         | O(log n) |
| top          | O(1) |
| build from n items | O(n) |

## Space Complexity
O(n)

## Priority Queue vs plain Heap
They're really the same underlying structure — "Priority Queue" is the
**abstract data type** (the interface: push/pop/top), and "Heap" is the
**concrete implementation** typically used to build it efficiently. Some
languages/libraries expose it directly as `priority_queue` (C++ STL) or
`heapq` (Python).

## Where it's used
- Dijkstra's shortest path algorithm (always expand the closest unvisited node).
- Huffman coding (always merge the two lowest-frequency nodes).
- Task/CPU scheduling by priority level.
- A* search algorithm (pathfinding in games/robotics).
- Merging K sorted lists/streams efficiently.

## When to use
Any time you need repeated access to the "most important" element from a
changing set of elements, where "important" is defined by some priority you
choose (max value, min value, urgency, cost, etc).


## C++ Implementation

```cpp
// =============================================================
// PRIORITY QUEUE - Max-Priority version, built on a Heap (array-based)
// Each element carries a (value, priority) pair. Highest priority
// is always at the top, served first via pop().
// This is the REAL implementation - O(log n) push/pop, unlike the
// O(n) demo version bundled inside 04_Queue.cpp for concept-only use.
// =============================================================
#include <iostream>
#include <vector>
using namespace std;

struct PQElement {
    int value;
    int priority;
};

class PriorityQueue {
private:
    vector<PQElement> heap; // array-based heap, index 0 = highest priority

    int parent(int i) { return (i - 1) / 2; }
    int leftChild(int i) { return 2 * i + 1; }
    int rightChild(int i) { return 2 * i + 2; }

    // Moves a freshly inserted element UP until the max-heap property
    // (parent priority >= child priority) is restored.
    void bubbleUp(int index) {
        while (index > 0 && heap[parent(index)].priority < heap[index].priority) {
            swap(heap[parent(index)], heap[index]);
            index = parent(index);
        }
    }

    // Moves the new root DOWN until the max-heap property is restored.
    // Called after pop(), since we move the last element to the root.
    void bubbleDown(int index) {
        int highest = index;
        int left = leftChild(index);
        int right = rightChild(index);
        int size = heap.size();

        if (left < size && heap[left].priority > heap[highest].priority) {
            highest = left;
        }
        if (right < size && heap[right].priority > heap[highest].priority) {
            highest = right;
        }

        if (highest != index) {
            swap(heap[index], heap[highest]);
            bubbleDown(highest);
        }
    }

public:
    bool isEmpty() {
        return heap.empty();
    }

    // O(log n) - insert at the end, bubble up to correct position.
    void push(int value, int priority) {
        heap.push_back({value, priority});
        bubbleUp(heap.size() - 1);
    }

    // O(1) - the highest priority element is always at the root.
    PQElement top() {
        if (isEmpty()) {
            cout << "Priority Queue is empty\n";
            return {-1, -1};
        }
        return heap[0];
    }

    // O(log n) - remove root, move last element up to root, bubble down.
    void pop() {
        if (isEmpty()) {
            cout << "Priority Queue is empty\n";
            return;
        }
        heap[0] = heap.back();
        heap.pop_back();
        if (!heap.empty()) {
            bubbleDown(0);
        }
    }

    int size() {
        return heap.size();
    }
};

int main() {
    PriorityQueue pq;

    // Simulating an ER: (patientId, urgency) - higher urgency treated first
    pq.push(101, 3);  // moderate
    pq.push(102, 9);  // critical
    pq.push(103, 1);  // minor
    pq.push(104, 7);  // serious

    cout << "Patients treated in order of urgency:\n";
    while (!pq.isEmpty()) {
        PQElement current = pq.top();
        cout << "  Patient " << current.value << " (urgency " << current.priority << ")\n";
        pq.pop();
    }
    // Expected order: 102 (9) -> 104 (7) -> 101 (3) -> 103 (1)

    return 0;
}

```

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
