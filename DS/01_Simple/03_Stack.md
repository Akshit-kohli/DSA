# Stack

## What it is
A linear data structure that follows **LIFO** — Last In, First Out.
The last element pushed is the first one popped.

## Real world analogy
A stack of plates. You add a plate on top, and you remove from the top too.
You can't pull a plate from the middle without disturbing everything above it.

## Core Operations
- `push(x)` — add element to the top
- `pop()` — remove element from the top
- `top()` / `peek()` — look at top element without removing it
- `isEmpty()` — check if stack has no elements

## Implementations
1. **Array-based** — fixed or dynamic array, track a `top` index.
2. **Linked List-based** — insert/delete only at head (head = top of stack).

## Time Complexity
| Operation | Array-based | Linked List-based |
|-----------|-------------|--------------------|
| push       | O(1) amortized | O(1)            |
| pop        | O(1)        | O(1)               |
| top/peek   | O(1)        | O(1)               |

## Space Complexity
O(n)

## Where it's actually used
- Function call stack (recursion) — every function call is "pushed", returns "pop".
- Undo/Redo in text editors.
- Balanced parenthesis checking `((()))`.
- Expression evaluation (infix to postfix, postfix evaluation).
- Backtracking algorithms (maze solving, DFS uses a stack internally).
- Browser back button history.

## When to use
Any problem involving "most recent first" or matching nested structures
(brackets, tags, function calls).


## C++ Implementation

```cpp
// =============================================================
// STACK - Array-based AND Linked-list-based implementation
// Plus a real use-case: balanced parenthesis checker.
// =============================================================
#include <iostream>
using namespace std;

// -------------------- ARRAY-BASED STACK --------------------
class ArrayStack {
private:
    int* data;
    int capacity;
    int topIndex; // index of the top element, -1 means empty

public:
    ArrayStack(int cap) {
        capacity = cap;
        data = new int[capacity];
        topIndex = -1; // -1 signals "nothing pushed yet"
    }

    bool isEmpty() {
        return topIndex == -1;
    }

    bool isFull() {
        return topIndex == capacity - 1;
    }

    // O(1) — just increment index and place value.
    void push(int value) {
        if (isFull()) {
            cout << "Stack Overflow\n";
            return;
        }
        topIndex++;
        data[topIndex] = value;
    }

    // O(1) — just read value and decrement index.
    // We don't actually erase memory, just move the "boundary".
    void pop() {
        if (isEmpty()) {
            cout << "Stack Underflow\n";
            return;
        }
        topIndex--;
    }

    int top() {
        if (isEmpty()) return -1;
        return data[topIndex];
    }

    ~ArrayStack() {
        delete[] data;
    }
};

// -------------------- LINKED LIST-BASED STACK --------------------
struct StackNode {
    int data;
    StackNode* next;
};

class LinkedStack {
private:
    StackNode* topNode; // head of list = top of stack

public:
    LinkedStack() { topNode = nullptr; }

    bool isEmpty() {
        return topNode == nullptr;
    }

    // O(1) — insert at head, no traversal needed.
    void push(int value) {
        StackNode* newNode = new StackNode();
        newNode->data = value;
        newNode->next = topNode;
        topNode = newNode;
    }

    // O(1) — remove head.
    void pop() {
        if (isEmpty()) {
            cout << "Stack Underflow\n";
            return;
        }
        StackNode* temp = topNode;
        topNode = topNode->next;
        delete temp;
    }

    int top() {
        if (isEmpty()) return -1;
        return topNode->data;
    }

    ~LinkedStack() {
        while (!isEmpty()) pop();
    }
};

// -------------------- REAL USE CASE --------------------
// Checks if brackets in a string are balanced, e.g. "{[()]}" -> true
// "{[(])}" -> false. This is the classic real-world stack problem.
bool isBalanced(string expr) {
    LinkedStack s;
    for (char c : expr) {
        if (c == '(' || c == '{' || c == '[') {
            s.push(c); // remember which opening bracket we saw
        } else if (c == ')' || c == '}' || c == ']') {
            if (s.isEmpty()) return false; // closing with nothing open

            char topChar = (char)s.top();
            s.pop();

            // check the closing bracket matches the most recent opener
            if (c == ')' && topChar != '(') return false;
            if (c == '}' && topChar != '{') return false;
            if (c == ']' && topChar != '[') return false;
        }
    }
    return s.isEmpty(); // if anything is left unclosed, it's false
}

int main() {
    cout << "--- Array Stack ---\n";
    ArrayStack as(5);
    as.push(10);
    as.push(20);
    as.push(30);
    cout << "Top: " << as.top() << "\n"; // 30
    as.pop();
    cout << "Top after pop: " << as.top() << "\n"; // 20

    cout << "\n--- Linked Stack ---\n";
    LinkedStack ls;
    ls.push(1);
    ls.push(2);
    cout << "Top: " << ls.top() << "\n"; // 2

    cout << "\n--- Balanced Parenthesis Check ---\n";
    cout << "{[()]} -> " << (isBalanced("{[()]}") ? "Balanced" : "Not Balanced") << "\n";
    cout << "{[(])} -> " << (isBalanced("{[(])}") ? "Balanced" : "Not Balanced") << "\n";

    return 0;
}

```

## 🚀 Advanced Systems & Architecture Insights

### 1. Call Stack & Hardware Support
The concept of a Stack is so fundamental that CPUs have dedicated hardware registers for it (e.g., `RSP` in x86-64). Function calls use the hardware stack for zero-overhead local variable allocation. This is why recursive algorithms can trigger a **Stack Overflow**—the OS typically limits the hardware stack to just a few megabytes (usually 8MB on Linux/macOS) to prevent runaway recursion from crashing the system.

### 2. std::deque under the hood
In C++, `std::stack` uses `std::deque` by default, not `std::vector`. Why?
A `std::vector` needs a single massive contiguous block of memory. A `std::deque` allocates fixed-size chunks (e.g., 4KB pages) and keeps an array of pointers to these chunks. This means `std::stack` never has to copy all its elements to a new memory location when it resizes. It just allocates a new chunk.

## 🔬 Hardware, Networking & OS Deep Dive

### 1. Hardware Stack & Stack Canaries
The OS hardware stack grows downwards in memory (from high addresses to low). To protect against Buffer Overflows (where an attacker pushes too much data to overwrite the return address pointer), modern compilers inject **Stack Canaries**—a randomized 8-byte integer pushed onto the stack just before the return address. If a stack-based structure (like a local array or `std::stack` backed by a local buffer) overflows, it corrupts the Canary. Before the function returns, the CPU checks the Canary; if it changed, the OS triggers a `SIGABRT` to prevent remote code execution.

### 2. Context Switching & Registers
When a thread context switch occurs (e.g., a network interrupt arrives), the OS kernel must save the current thread's entire CPU state (all general-purpose registers, floating-point registers, and the Stack Pointer `RSP`) into memory, and load the new thread's state. Using massive stack-allocated objects increases the risk of blowing past the thread's allocated stack space during a deep context-switch chain in kernel space.

## 👑 Masterclass: Security, Scaling & Metaprogramming

### 1. 🛡️ Security: Return-Oriented Programming (ROP)
When modern OSes deployed non-executable stacks (DEP/NX) to prevent attackers from executing their injected shellcode, hackers invented ROP. 
Attackers overflow a stack buffer just enough to overwrite the return address, pointing it to tiny, already-existing snippets of executable code in the standard C library (called "gadgets"). By chaining together these gadgets (e.g., `pop rdi; ret`, `call system`), they use the program's own stack against it to execute arbitrary commands without injecting any code.

### 2. 🌍 Distributed Systems: Distributed Call Stacks (Tracing)
In microservice architectures (like Netflix or Uber), a single user request might jump across 50 different microservices. You cannot use a local CPU stack to trace errors. Instead, engineers use **Distributed Tracing** (e.g., Jaeger, OpenTelemetry). Every request generates a unique Trace ID, and each service pushes a "Span" to a centralized logging system, effectively building a massive, cross-server Call Stack for debugging.
