# C++ STL: `std::list` and `std::forward_list`

## What is it?
The C++ STL provides built-in Linked List classes:
- **`std::list`**: A Doubly Linked List. Nodes have pointers to both the next and previous nodes.
- **`std::forward_list`**: A Singly Linked List. Nodes only have a pointer to the next node.

## Behind the Scenes
- **`std::list`**: Every time you add an element, it calls `new` to allocate a separate chunk of memory (a node) on the heap. This node stores the value, a `prev` pointer, and a `next` pointer. Because nodes are scattered randomly in memory, `std::list` is not cache-friendly compared to `std::vector`.
- **`std::forward_list`**: Similar to `std::list`, but each node only has a `next` pointer. This saves memory (one pointer per node) and is slightly faster for some operations, but you can only traverse it forwards.

## When to use what?
- **Avoid Linked Lists by default.** In modern C++, `std::vector` is usually faster even for insertions/deletions because contiguous memory is much faster for the CPU cache to read.
- Use **`std::list`** when you are doing *many* insertions and deletions in the *middle* of the sequence, AND you already have an iterator pointing to that exact location (so you don't have to spend $O(N)$ time traversing to find it).
- Use **`std::forward_list`** when you need a linked list but are extremely constrained on memory.

## Common Built-in Functions (`std::list`)
```cpp
#include <iostream>
#include <list>

int main() {
    std::list<int> dll = {10, 20, 30};

    // 1. push_back() / push_front(): Add to end/start. O(1).
    dll.push_back(40);  // dll: [10, 20, 30, 40]
    dll.push_front(5);  // dll: [5, 10, 20, 30, 40]

    // 2. pop_back() / pop_front(): Remove from end/start. O(1).
    dll.pop_back();     // dll: [5, 10, 20, 30]
    dll.pop_front();    // dll: [10, 20, 30]

    // 3. size(): Number of elements. O(1) in C++11 onwards.
    int s = dll.size();

    // 4. Accessing elements: NO `dll[i]`. You must use iterators!
    // dll[1]; // ERROR! Linked lists don't support random access.
    
    auto it = dll.begin();
    std::advance(it, 1); // Move iterator 1 step forward (O(N) operation)
    // *it is now 20

    // 5. insert() / erase(): Insert/remove at iterator. O(1) time complexity!
    // (Assuming you already have the iterator at the right spot)
    dll.insert(it, 15); // dll: [10, 15, 20, 30]
    
    // 6. remove(): Removes all elements equal to a specific value. O(N).
    dll.remove(20);     // dll: [10, 15, 30]

    return 0;
}
```
