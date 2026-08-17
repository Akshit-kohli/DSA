# C++ STL: `std::priority_queue` (Heap Equivalent)

## What is it?
In C++, a Heap data structure is implemented as `std::priority_queue`. 
By default, it is a **Max-Heap** (the largest element is at the top).

## Behind the Scenes
- Like `std::stack`, `std::priority_queue` is a **Container Adapter**. 
- It wraps around an underlying container, which is a `std::vector` by default. 
- It uses the standard library algorithms `std::make_heap`, `std::push_heap`, and `std::pop_heap` to maintain the heap property inside that vector.
- Because it's stored in a `vector` (a contiguous array), it is incredibly cache-friendly and fast, while providing $O(\log N)$ insertions and $O(\log N)$ removals of the top element.

## When to use what?
- Use **`std::priority_queue`** whenever you need to repeatedly pull the "maximum" (or "minimum") element from a dynamically changing collection of items. (e.g., Dijkstra's Shortest Path algorithm, Huffman Coding, finding the top K elements).
- To make a **Min-Heap**, you have to pass extra template parameters to change the sorting comparator (see example below).

## Common Built-in Functions
```cpp
#include <iostream>
#include <queue>
#include <vector>

int main() {
    // === MAX HEAP (Default) ===
    std::priority_queue<int> maxHeap;

    // 1. push(): Add element. O(log N).
    maxHeap.push(10);
    maxHeap.push(30);
    maxHeap.push(20);
    // Heap internally structured. Top is 30.

    // 2. top(): Access the largest element. O(1).
    std::cout << "Max: " << maxHeap.top() << std::endl; // 30

    // 3. pop(): Remove the top element. O(log N).
    // IMPORTANT: It does NOT return the element.
    maxHeap.pop(); 
    // Now top is 20.

    // 4. size() & empty(). O(1).
    int s = maxHeap.size(); // 2
    bool e = maxHeap.empty(); // false


    // === MIN HEAP ===
    // To make a min-heap, we have to specify the underlying container 
    // (std::vector<int>) and the comparator (std::greater<int>).
    std::priority_queue<int, std::vector<int>, std::greater<int>> minHeap;

    minHeap.push(10);
    minHeap.push(30);
    minHeap.push(20);

    // Now top() will return the SMALLEST element.
    std::cout << "Min: " << minHeap.top() << std::endl; // 10
    minHeap.pop(); // Removes 10. Next top is 20.

    // === Custom Structs ===
    // If you want a priority queue of custom objects, you must overload the 
    // `<` operator for your struct, or provide a custom comparator.

    return 0;
}
```
