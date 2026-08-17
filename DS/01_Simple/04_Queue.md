# Queue

## What it is
A linear data structure that follows **FIFO** — First In, First Out.
The first element added is the first one removed.

## Real world analogy
A line at a ticket counter. Whoever joins first gets served first. New people
join at the back (rear), service happens from the front.

## Types
1. **Simple Queue** — enqueue at rear, dequeue from front.
2. **Circular Queue** — rear wraps around to the beginning when it hits the
   end, reusing freed space instead of wasting it (fixes the "false full"
   problem of a naive array queue).
3. **Deque (Double-Ended Queue)** — insertion/deletion allowed at BOTH ends.
4. **Priority Queue** — each element has a priority; the highest (or lowest)
   priority element is served first, not necessarily the oldest one.
   Usually implemented internally with a Heap.

## Core Operations
- `enqueue(x)` — add to rear
- `dequeue()` — remove from front
- `front()` — peek at front element
- `isEmpty()`

## Time Complexity
| Operation | Simple Queue (array) | Circular Queue | Linked List Queue |
|-----------|------------------------|-----------------|---------------------|
| enqueue    | O(1) (O(n) if naive resize/shift) | O(1) | O(1) |
| dequeue    | O(n) if shifting, O(1) with front pointer | O(1) | O(1) |

## Space Complexity
O(n)

## Why Circular Queue exists
In a plain array queue, once you dequeue from the front, that slot is wasted —
even though rear can't use it because it thinks the array is full past its
current position. Circular queue wraps the rear index back to 0 using modulo
arithmetic, reclaiming that dead space.

## Where it's used
- CPU task scheduling (round robin).
- Handling requests in web servers (first request in, first served).
- BFS traversal in graphs/trees.
- Printer job spooling.
- Priority Queue → Dijkstra's algorithm, Huffman coding, OS process scheduling.


## C++ Implementation

```cpp
// =============================================================
// QUEUE - Simple Queue, Circular Queue, and a basic Priority Queue
// =============================================================
#include <iostream>
using namespace std;

// -------------------- CIRCULAR QUEUE (array-based) --------------------
// Chosen over a "simple" array queue because it actually reuses space
// properly — a naive simple queue either wastes space or needs O(n) shifting.
class CircularQueue {
private:
    int* data;
    int capacity;
    int frontIndex;
    int rearIndex;
    int count; // how many elements currently in queue

public:
    CircularQueue(int cap) {
        capacity = cap;
        data = new int[capacity];
        frontIndex = 0;
        rearIndex = -1;
        count = 0;
    }

    bool isEmpty() { return count == 0; }
    bool isFull() { return count == capacity; }

    // O(1) — rear wraps around using modulo, reusing freed slots.
    void enqueue(int value) {
        if (isFull()) {
            cout << "Queue is full\n";
            return;
        }
        rearIndex = (rearIndex + 1) % capacity; // wrap around if needed
        data[rearIndex] = value;
        count++;
    }

    // O(1) — front also wraps around using modulo.
    void dequeue() {
        if (isEmpty()) {
            cout << "Queue is empty\n";
            return;
        }
        frontIndex = (frontIndex + 1) % capacity;
        count--;
    }

    int front() {
        if (isEmpty()) return -1;
        return data[frontIndex];
    }

    ~CircularQueue() {
        delete[] data;
    }
};

// -------------------- BASIC PRIORITY QUEUE --------------------
// Simplified version using an unsorted array. Real ones use a Heap
// for O(log n) insert/extract, but this shows the CONCEPT clearly:
// "highest priority served first", not "oldest served first".
class SimplePriorityQueue {
private:
    static const int MAXN = 100;
    int data[MAXN];
    int priorities[MAXN];
    int count;

public:
    SimplePriorityQueue() { count = 0; }

    // O(1) — just append, we don't sort on insert.
    void enqueue(int value, int priority) {
        data[count] = value;
        priorities[count] = priority;
        count++;
    }

    // O(n) — must scan everything to find the highest priority item,
    // since we didn't keep it sorted. A real Heap-based PQ does this
    // in O(log n) instead.
    void dequeue() {
        if (count == 0) {
            cout << "Priority Queue is empty\n";
            return;
        }
        int highestIdx = 0;
        for (int i = 1; i < count; i++) {
            if (priorities[i] > priorities[highestIdx]) {
                highestIdx = i;
            }
        }
        // shift everything after highestIdx to the left, removing it
        for (int i = highestIdx; i < count - 1; i++) {
            data[i] = data[i + 1];
            priorities[i] = priorities[i + 1];
        }
        count--;
    }

    int peekHighest() {
        if (count == 0) return -1;
        int highestIdx = 0;
        for (int i = 1; i < count; i++) {
            if (priorities[i] > priorities[highestIdx]) {
                highestIdx = i;
            }
        }
        return data[highestIdx];
    }
};

int main() {
    cout << "--- Circular Queue ---\n";
    CircularQueue cq(3);
    cq.enqueue(10);
    cq.enqueue(20);
    cq.enqueue(30);
    cout << "Front: " << cq.front() << "\n"; // 10
    cq.dequeue();
    cq.enqueue(40); // reuses the slot freed by dequeue, proving it's circular
    cout << "Front after dequeue+enqueue: " << cq.front() << "\n"; // 20

    cout << "\n--- Priority Queue ---\n";
    SimplePriorityQueue pq;
    pq.enqueue(100, 1);  // low priority
    pq.enqueue(200, 5);  // high priority
    pq.enqueue(300, 3);  // medium priority
    cout << "Highest priority element: " << pq.peekHighest() << "\n"; // 200
    pq.dequeue();
    cout << "Next highest: " << pq.peekHighest() << "\n"; // 300

    return 0;
}

```

## 🚀 Advanced Systems & Architecture Insights

### 1. Lock-Free Concurrency & Ring Buffers
In High-Frequency Trading (HFT) and game engines, standard Queues are too slow because they require Mutex locks for thread safety. Instead, engineers use **Ring Buffers** (Circular Queues) over contiguous arrays to build **Lock-Free SPSC (Single Producer, Single Consumer) Queues**. By using atomic operations on the `head` and `tail` indices, threads can communicate with zero locking overhead.

### 2. The False Sharing Problem
When implementing a concurrent Queue, the `head` index (modified by the consumer) and the `tail` index (modified by the producer) often sit next to each other in memory (in the same struct). 
Because they share the same **64-byte Cache Line**, every time the producer updates the `tail`, it invalidates the consumer's cache line, causing a massive performance drop known as **False Sharing**. Advanced implementations use **Memory Padding** (`alignas(64)`) to force the `head` and `tail` onto completely separate cache lines.

## 🔬 Hardware, Networking & OS Deep Dive

### 1. Memory Ordering & CPU Pipelining in Lock-Free Queues
When building high-speed trading architectures, standard Mutexes take microseconds (an eternity). Lock-free queues use C++ `std::atomic`. But hardware is sneaky: modern CPUs execute instructions **Out-of-Order**. 
If a producer writes data to the queue and then updates the `tail` pointer, the CPU might reorder those instructions, updating the `tail` *before* the data is fully in L1 cache!
**Low-Level Fix:** We must use Memory Barriers (`std::memory_order_release` on the write, and `std::memory_order_acquire` on the read). This hardware-level fence forces the CPU pipeline to halt out-of-order execution, guaranteeing the consumer sees the data *before* seeing the updated pointer.

### 2. Network Packet Queues (NIC RX/TX Rings)
At the lowest networking level, your Network Interface Card (NIC) communicates with the OS via Ring Queues (RX/TX rings) mapped into kernel memory via PCI-Express. When a packet arrives, the NIC DMA controller writes it directly into the Ring Queue in RAM and triggers a Hardware Interrupt. If your software Queue is too slow to pull packets, the Ring Queue overflows, and the NIC silently drops packets at the hardware level.

## 👑 Masterclass: Security, Scaling & Metaprogramming

### 1. 🌍 Distributed Systems: Kafka & Append-Only Logs
When scaling queues to handle millions of messages per second (e.g., Uber tracking every ride location), standard memory-based Queues fail. Apache Kafka flipped the queue paradigm: instead of deleting a message after a consumer reads it, Kafka writes all messages to an **Immutable Append-Only Log on Disk**.
Consumers just keep an integer pointer (an offset) to where they are in the log. This allows thousands of consumers to read the same queue concurrently with zero locking, and disk sequential I/O scales insanely well.

### 2. 🛡️ Security: Queue Flooding & Backpressure
If attackers send requests faster than a server's Queue can process them (a DDoS attack), the Queue grows infinitely until the server hits an Out-Of-Memory (OOM) crash. Enterprise systems use **Backpressure**: when the queue reaches 80% capacity, it automatically starts dropping connections or sending HTTP 429 (Too Many Requests), prioritizing survival over completeness.
