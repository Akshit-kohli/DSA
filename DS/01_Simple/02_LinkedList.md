# Linked List

## What it is
A linear data structure where each element ("node") holds data + a pointer to
the next node. Unlike arrays, memory is NOT contiguous — nodes can live
anywhere in memory, connected only by pointers.

## Real world analogy
A treasure hunt / chain of clues. Each clue tells you where the next clue is.
You can't jump straight to clue #5 — you must walk the chain from clue #1.

## Types
1. **Singly Linked List** — each node points to the next only. One-directional.
2. **Doubly Linked List** — each node points to both next AND previous.
   Costs extra memory (one more pointer) but allows backward traversal.
3. **Circular Linked List** — the last node points back to the first node
   instead of pointing to null. Useful for round-robin scheduling, etc.

## Time Complexity
| Operation             | Singly LL | Doubly LL |
|-------------------------|----------|-----------|
| Access by index (traverse)| O(n)   | O(n)      |
| Search                    | O(n)   | O(n)      |
| Insert at head             | O(1)  | O(1)      |
| Insert at tail (no tail ptr)| O(n) | O(1) with tail ptr |
| Delete at head              | O(1) | O(1)      |
| Delete at tail (singly, no tail ptr)| O(n) | O(1) with tail ptr |

## Space Complexity
O(n) — plus extra overhead per node for storing pointer(s), unlike arrays.

## Array vs Linked List
| Aspect            | Array                 | Linked List           |
|--------------------|------------------------|-------------------------|
| Memory layout       | Contiguous            | Scattered (heap)       |
| Random access        | O(1)                  | O(n)                   |
| Insert/Delete at start| O(n)                 | O(1)                   |
| Cache friendliness    | Good                 | Poor (pointer chasing) |
| Memory overhead        | None extra          | Extra pointer per node |

## When to use
- Frequent insertions/deletions at the beginning or in the middle (once you
  already have a pointer to that position).
- Size is unknown/changes a lot and you want to avoid the cost of resizing
  and shifting that arrays require.

## When NOT to use
- You need fast random access (`arr[500000]`) — arrays win here.
- Memory is very constrained — pointer overhead adds up.


## C++ Implementation

```cpp
// =============================================================
// LINKED LIST - Singly, Doubly, and Circular, all in one file
// so you can compare the node structures and logic directly.
// =============================================================
#include <iostream>
using namespace std;

// -------------------- SINGLY LINKED LIST --------------------
struct SNode {
    int data;
    SNode* next; // pointer to the next node, nullptr if last
};

class SinglyLinkedList {
private:
    SNode* head; // pointer to first node

public:
    SinglyLinkedList() { head = nullptr; }

    // Insert at head. O(1) because we only touch the front.
    void insertAtHead(int value) {
        SNode* newNode = new SNode();
        newNode->data = value;
        newNode->next = head; // new node points to old head
        head = newNode;        // head now points to new node
    }

    // Insert at tail. O(n) because we must walk to the end
    // (no tail pointer kept in this simple version on purpose,
    // to show the real cost without one).
    void insertAtTail(int value) {
        SNode* newNode = new SNode();
        newNode->data = value;
        newNode->next = nullptr;

        if (head == nullptr) {
            head = newNode;
            return;
        }
        SNode* temp = head;
        while (temp->next != nullptr) { // walk till last node
            temp = temp->next;
        }
        temp->next = newNode;
    }

    // Delete first occurrence of a value. O(n).
    void deleteValue(int value) {
        if (head == nullptr) return;

        if (head->data == value) { // special case: deleting head
            SNode* toDelete = head;
            head = head->next;
            delete toDelete;
            return;
        }

        SNode* current = head;
        while (current->next != nullptr && current->next->data != value) {
            current = current->next;
        }

        if (current->next != nullptr) { // found it
            SNode* toDelete = current->next;
            current->next = current->next->next; // bypass the node
            delete toDelete;
        }
    }

    void print() {
        SNode* temp = head;
        while (temp != nullptr) {
            cout << temp->data << " -> ";
            temp = temp->next;
        }
        cout << "NULL\n";
    }

    ~SinglyLinkedList() {
        // free every node to avoid memory leaks
        while (head != nullptr) {
            SNode* toDelete = head;
            head = head->next;
            delete toDelete;
        }
    }
};

// -------------------- DOUBLY LINKED LIST --------------------
struct DNode {
    int data;
    DNode* next;
    DNode* prev; // extra pointer compared to singly list
};

class DoublyLinkedList {
private:
    DNode* head;
    DNode* tail; // keeping a tail pointer makes tail insert O(1)

public:
    DoublyLinkedList() { head = nullptr; tail = nullptr; }

    // Insert at tail. O(1) because we keep a tail pointer,
    // unlike our singly linked list above.
    void insertAtTail(int value) {
        DNode* newNode = new DNode();
        newNode->data = value;
        newNode->next = nullptr;
        newNode->prev = tail;

        if (tail != nullptr) {
            tail->next = newNode;
        } else {
            head = newNode; // list was empty
        }
        tail = newNode;
    }

    // Print forward and backward to prove both directions work.
    void printForward() {
        DNode* temp = head;
        while (temp != nullptr) {
            cout << temp->data << " <-> ";
            temp = temp->next;
        }
        cout << "NULL\n";
    }

    void printBackward() {
        DNode* temp = tail;
        while (temp != nullptr) {
            cout << temp->data << " <-> ";
            temp = temp->prev;
        }
        cout << "NULL\n";
    }

    ~DoublyLinkedList() {
        while (head != nullptr) {
            DNode* toDelete = head;
            head = head->next;
            delete toDelete;
        }
    }
};

// -------------------- CIRCULAR LINKED LIST --------------------
struct CNode {
    int data;
    CNode* next;
};

class CircularLinkedList {
private:
    CNode* head;

public:
    CircularLinkedList() { head = nullptr; }

    // Insert at end, then re-link last node's next to head,
    // keeping the "circle" intact.
    void insert(int value) {
        CNode* newNode = new CNode();
        newNode->data = value;

        if (head == nullptr) {
            head = newNode;
            newNode->next = head; // points to itself
            return;
        }

        CNode* temp = head;
        while (temp->next != head) { // stop when we're back at head
            temp = temp->next;
        }
        temp->next = newNode;
        newNode->next = head;
    }

    // Must print exactly `count` nodes, since there's no NULL
    // to naturally stop at — it loops forever otherwise.
    void print(int count) {
        if (head == nullptr) return;
        CNode* temp = head;
        for (int i = 0; i < count; i++) {
            cout << temp->data << " -> ";
            temp = temp->next;
        }
        cout << "(back to head)\n";
    }
};

int main() {
    cout << "--- Singly Linked List ---\n";
    SinglyLinkedList sll;
    sll.insertAtHead(10);
    sll.insertAtHead(20);
    sll.insertAtTail(30);
    sll.print(); // 20 -> 10 -> 30 -> NULL
    sll.deleteValue(10);
    sll.print(); // 20 -> 30 -> NULL

    cout << "\n--- Doubly Linked List ---\n";
    DoublyLinkedList dll;
    dll.insertAtTail(1);
    dll.insertAtTail(2);
    dll.insertAtTail(3);
    dll.printForward();  // 1 <-> 2 <-> 3 <-> NULL
    dll.printBackward(); // 3 <-> 2 <-> 1 <-> NULL

    cout << "\n--- Circular Linked List ---\n";
    CircularLinkedList cll;
    cll.insert(100);
    cll.insert(200);
    cll.insert(300);
    cll.print(6); // shows it looping around twice

    return 0;
}

```

## 🚀 Advanced Systems & Architecture Insights

### 1. The Cache Thrashing Nightmare (Why Linked Lists are slow)
In modern computing, RAM is incredibly slow compared to the CPU. A CPU cycle takes ~0.3ns, reading from L1 cache takes ~1ns, but reading from Main Memory takes **~100ns**. 
Because Linked List nodes are allocated individually via `new`/`malloc`, they are scattered randomly across the heap. Traversing a linked list means jumping wildly around memory (**Pointer Chasing**). This guarantees continuous **Cache Misses**, stalling the CPU for hundreds of cycles per node. In practice, a contiguous Array is often 10x to 100x faster than a Linked List even for operations where the Linked List supposedly has the $O(1)$ theoretical advantage.

### 2. Intrusive vs. Extrusive Linked Lists
- **Extrusive (STL `std::list`)**: The list node contains the data. You have a `Node<T>` that wraps your object.
- **Intrusive (Linux Kernel `list_head`)**: The object contains the node pointers. There is no separate allocation for the node. This drastically reduces memory fragmentation and pointer indirection, which is why operating systems rely heavily on Intrusive lists.

### 3. Custom Memory Pools
To solve the cache issue, high-performance systems implementing Linked Lists will use a **Memory Pool** or Slab Allocator. Instead of `malloc`ing individual nodes, they allocate a massive contiguous array of nodes upfront, and the "pointers" are just integer indices into this array. This brings back cache locality while preserving $O(1)$ insertions/deletions.

## 🔬 Hardware, Networking & OS Deep Dive

### 1. The `malloc` Tax & tcmalloc
Every `new Node()` calls the OS memory allocator. Standard `glibc malloc` uses a global lock or arena locks, which severely bottlenecks multi-threaded insertions. Furthermore, each allocation adds 8-16 bytes of hidden metadata header just to track the chunk size.
**Low-Level Fix:** Tech giants use custom allocators like **jemalloc** (Meta) or **tcmalloc** (Google) which maintain thread-local caches. However, even these can't fix the fundamental scattered memory layout of linked lists. 

### 2. Network Serialization Disaster
You cannot send a Linked List over a network. The pointers are memory addresses valid only in the sender's Virtual Address Space. To transmit it, you must traverse it and serialize it into a contiguous byte buffer (an Array!). The deserializer on the receiving end must then perform $N$ `malloc` calls to reconstruct it, shredding CPU time and network latency.

### 3. MESI Cache Coherency Protocol
If Thread A modifies `Node->value` and Thread B reads `Node->value`, the CPU cores must communicate over the memory bus using the MESI protocol. If a Linked List node spans across a cache-line boundary (because it wasn't strictly aligned during allocation), modifying one node could accidentally invalidate the cache line of an unrelated adjacent object in RAM, causing silent performance degradation.

## 👑 Masterclass: Security, Scaling & Metaprogramming

### 1. 🛡️ Security: Use-After-Free (UAF) & Double Free
Because Linked Lists require manual dynamic memory management for every node, they are prime targets for memory corruption. 
- **Use-After-Free:** If Thread A deletes a node but Thread B still has a pointer to it and tries to read/write it, an attacker can carefully allocate malicious data exactly where the freed node used to be, hijacking Thread B's execution.
- **Double Free:** Deleting the same node twice corrupts the internal linked-list metadata that the OS memory allocator (`glibc malloc`) uses to track free chunks, allowing attackers to overwrite arbitrary memory locations.

### 2. 🌍 Distributed Systems: The Blockchain
A Blockchain is essentially a highly secure, distributed Singly Linked List. Instead of a standard pointer holding a memory address (`Node* next`), each block holds a **Cryptographic Hash** (e.g., SHA-256) of the previous block's data. This guarantees that if an attacker alters a single byte in a historical block, it breaks the hash linkage for every subsequent block, immediately exposing the tampering to the entire P2P network.
