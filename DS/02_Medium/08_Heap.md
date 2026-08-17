# Heap

## What it is
A **Complete Binary Tree** (all levels full except possibly the last, filled
left to right) that satisfies the **Heap Property**:
- **Min-Heap**: every parent is SMALLER than or equal to its children.
  Root is always the minimum element.
- **Max-Heap**: every parent is GREATER than or equal to its children.
  Root is always the maximum element.

Note: a Heap is NOT a BST. Left/right order doesn't matter, only
parent-vs-children matters.

## Real world analogy
A hospital emergency room. The most critical patient (highest priority) is
always seen first, regardless of arrival order — that's the root of a max-heap.

## Array Representation (how it's actually implemented)
Because it's a *complete* tree, a Heap can be stored in a plain array with no
pointers at all, using index math:
```
For node at index i (0-indexed):
  left child  = 2*i + 1
  right child = 2*i + 2
  parent      = (i - 1) / 2
```
This is why heaps are memory-efficient compared to pointer-based trees.

## Core Operations
- **Insert** — add at the end of the array, then "bubble up" (swap with
  parent) until heap property is restored.
- **Extract Min/Max** — remove root, move the LAST element to root, then
  "bubble down" (swap with smaller/larger child) until property restored.
- **Peek** — O(1), just read index 0.

## Time Complexity
| Operation      | Time      |
|------------------|-----------|
| Insert            | O(log n) |
| Extract Min/Max   | O(log n) |
| Peek               | O(1)     |
| Build Heap from array| O(n)  (surprisingly, not O(n log n)) |

## Space Complexity
O(n)

## Where it's used
- Priority Queues (real ones, not the O(n) demo version).
- Heap Sort.
- Dijkstra's shortest path algorithm.
- Finding K largest/smallest elements efficiently.
- Median maintenance (using two heaps, one min + one max).

## When to use
Whenever you repeatedly need the min or max element and the set changes
(insertions/removals) over time.


## C++ Implementation

```cpp
// =============================================================
// HEAP - Min-Heap implemented using a plain array (no pointers),
// showing insert (bubble up) and extractMin (bubble down).
// =============================================================
#include <iostream>
#include <vector>
using namespace std;

class MinHeap {
private:
    vector<int> heap; // array representation, index 0 = root

    int parent(int i) { return (i - 1) / 2; }
    int leftChild(int i) { return 2 * i + 1; }
    int rightChild(int i) { return 2 * i + 2; }

    // Moves a newly inserted element UP until heap property holds.
    // Called after every insert, since new elements go to the end.
    void bubbleUp(int index) {
        while (index > 0 && heap[parent(index)] > heap[index]) {
            swap(heap[parent(index)], heap[index]);
            index = parent(index); // keep moving up
        }
    }

    // Moves the new root DOWN until heap property holds.
    // Called after extractMin, since we move the last element to root.
    void bubbleDown(int index) {
        int smallest = index;
        int left = leftChild(index);
        int right = rightChild(index);
        int size = heap.size();

        // find the smallest among node, left child, right child
        if (left < size && heap[left] < heap[smallest]) {
            smallest = left;
        }
        if (right < size && heap[right] < heap[smallest]) {
            smallest = right;
        }

        // if the node itself isn't the smallest, swap down and keep going
        if (smallest != index) {
            swap(heap[index], heap[smallest]);
            bubbleDown(smallest);
        }
    }

public:
    // O(log n) — insert at end (array push_back), then fix upward.
    void insert(int value) {
        heap.push_back(value);
        bubbleUp(heap.size() - 1);
    }

    // O(1) — root of a min-heap is always the smallest element.
    int getMin() {
        if (heap.empty()) return -1;
        return heap[0];
    }

    // O(log n) — remove root, move last element to root, fix downward.
    void extractMin() {
        if (heap.empty()) {
            cout << "Heap is empty\n";
            return;
        }
        heap[0] = heap.back(); // move last element to the root
        heap.pop_back();       // shrink the array
        if (!heap.empty()) {
            bubbleDown(0); // restore heap property from the top
        }
    }

    void printHeap() {
        for (int val : heap) cout << val << " ";
        cout << "\n";
    }
};

int main() {
    MinHeap h;

    h.insert(10);
    h.insert(4);
    h.insert(15);
    h.insert(1);
    h.insert(7);

    cout << "Heap array (min at index 0): ";
    h.printHeap(); // won't be sorted, just satisfies heap property

    cout << "Min element: " << h.getMin() << "\n"; // 1

    h.extractMin();
    cout << "After extractMin, new min: " << h.getMin() << "\n"; // 4
    cout << "Heap array now: ";
    h.printHeap();

    return 0;
}

```

## 🚀 Advanced Systems & Architecture Insights

### 1. D-ary Heaps vs Binary Heaps
A binary heap uses an array layout where children are at `2i+1` and `2i+2`. This is great, but as the heap gets large, jumping from a node to its child often jumps to a completely different cache line (a Cache Miss).
To optimize this, high-performance schedulers use **D-ary Heaps** (e.g., 4-ary or 8-ary). A 4-ary heap has 4 children per node. This makes the tree much shallower (reducing the number of jumps) and perfectly packs the 4 children into a single 64-byte Cache Line, significantly reducing cache misses during the `heapify` (percolation) process.

### 2. Branch Prediction Failures
When percolating down a heap, the CPU has to constantly compare the left child with the right child, and then the parent with the largest child. Because the data is somewhat randomized, the CPU's **Branch Predictor** fails roughly 50% of the time, causing Pipeline Flushes. Advanced "Branchless" programming techniques using bitwise operations or `cmov` (conditional move) instructions are often used to speed up heap operations.

## 🔬 Hardware, Networking & OS Deep Dive

### 1. Cache Oblivious Algorithms
A standard Binary Heap starts at index 0 and children are at `2i+1, 2i+2`. While better than pointers, jumping from level to level still triggers cache misses once the heap exceeds the L2 Cache size (~256KB).
Researchers designed **Cache-Oblivious** data structures (like the van Emde Boas layout) that map the tree into the array using recursive spatial clustering. This ensures that a parent and its subtrees are always packed tightly into the same cache lines, maintaining near-optimal cache hit rates regardless of the hardware's specific cache sizes.

### 2. Networking: Priority Packets & QoS
In network routers, packets are processed using hardware-implemented Priority Queues. Deep Packet Inspection (DPI) assigns a QoS (Quality of Service) priority to each packet. Standard heaps are too slow for routers handling 100+ Gigabits per second. Hardware routers implement Heaps directly in **ASICs or FPGAs** using massive parallel sorting networks, ensuring $O(1)$ constant latency for packet dequeuing.

## 👑 Masterclass: Security, Scaling & Metaprogramming

### 1. 🌍 Distributed Systems: CRDTs (Conflict-Free Replicated Data Types)
When multiple people edit a Google Doc offline and reconnect, how does the server merge the changes without locking or overwriting data? They use **CRDTs**. These are highly specialized data structures (often complex trees or graphs) mathematically designed so that concurrent operations are commutative. No matter what order the network delivers the packets from different users, every node's data structure ultimately converges to the exact same state without central coordination.

### 2. 🛡️ Security: Memory Leaks & OOM Kills
Advanced structures with complex pointer logic (like Tries or Skip Lists) are prone to memory leaks if custom destructors fail to traverse all paths correctly during an exception throw. In a server environment, a leak of just a few kilobytes per request will silently consume all RAM over days or weeks. The Linux kernel's **OOM (Out-Of-Memory) Killer** will brutally terminate the process without warning, leading to catastrophic downtime. Modern systems mandate RAII (Resource Acquisition Is Initialization) and Smart Pointers to mathematically guarantee memory cleanup.
