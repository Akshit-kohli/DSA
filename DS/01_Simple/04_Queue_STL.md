# C++ STL: `std::queue` and `std::deque`

## What is it?
- **`std::queue`**: A built-in FIFO (First-In, First-Out) data structure.
- **`std::deque`**: A Double-Ended Queue (pronounced "deck"). Elements can be efficiently added or removed from *both* the front and the back.

## Behind the Scenes
- **`std::queue`**: Like `std::stack`, it is a "Container Adapter." By default, it wraps around a `std::deque` and restricts the interface so you can only `push` at the back and `pop` from the front.
- **`std::deque`**: Behind the scenes, it is usually implemented as a dynamic array of fixed-size arrays (chunks). When you run out of space at the front or back, it allocates a new chunk of memory and adds a pointer to it. This allows $O(1)$ insertions/deletions at both ends without having to shift massive blocks of memory (like a `std::vector` would if you inserted at the front).

## When to use what?
- Use **`std::queue`** for standard FIFO operations like BFS (Breadth-First Search) in graphs, scheduling tasks, or waiting lines.
- Use **`std::deque`** when you need a queue but *also* need to insert/remove from both ends (e.g., Sliding Window Maximum problems), or when you need queue behavior but also need to randomly access elements via `myDeque[i]`.

## Common Built-in Functions (`std::queue`)
```cpp
#include <iostream>
#include <queue>

int main() {
    std::queue<int> q;

    // 1. push(): Add element to the back. O(1).
    q.push(10);
    q.push(20);
    q.push(30);
    // Queue: 10 (front) -> 20 -> 30 (back)

    // 2. front(): Look at the first element (next to be processed). O(1).
    int first = q.front(); // 10

    // 3. back(): Look at the last element added. O(1).
    int last = q.back();   // 30

    // 4. pop(): Remove the front element. O(1).
    // IMPORTANT: pop() does NOT return the element!
    q.pop(); // Removes 10. Queue is now: 20 -> 30

    // 5. size() & empty()
    int s = q.size(); // 2
    bool empty = q.empty(); // false

    // Processing a queue
    while (!q.empty()) {
        std::cout << q.front() << " ";
        q.pop();
    }

    return 0;
}
```

## Extra: `std::deque` basics
```cpp
#include <deque>

std::deque<int> dq;
dq.push_back(10);   // dq: [10]
dq.push_front(20);  // dq: [20, 10]
dq.pop_back();      // dq: [20]
dq.pop_front();     // dq: []
// You can also use index access: dq[0]
```
