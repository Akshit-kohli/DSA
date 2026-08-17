# C++ STL: `std::vector` and `std::array`

## What is it?
In C++, the Standard Template Library (STL) provides built-in array equivalents. 
- **`std::array`**: A fixed-size, static array.
- **`std::vector`**: A dynamic array that can grow and shrink in size. This is the most commonly used data structure in C++.

## Behind the Scenes
- **`std::array`**: A thin wrapper around a raw C-style array (`int arr[10]`). It's allocated on the stack (if declared locally) and has zero performance overhead compared to raw arrays, but it provides useful safety features like knowing its own `.size()` and offering bounds checking with `.at()`.
- **`std::vector`**: It manages a dynamic array allocated on the heap. Internally, it keeps track of:
  1. The allocated memory block.
  2. The `size` (number of actual elements currently in it).
  3. The `capacity` (how much space is allocated before it needs to grow).
  When you add an element and `size == capacity`, the vector allocates a new, larger array (usually 2x the size), copies the old elements over, deletes the old array, and then adds the new element. 

## When to use what?
- Use **`std::vector`** as your default "list" data structure. Use it when you need to add/remove items, or when you don't know the exact number of elements at compile time.
- Use **`std::array`** only when you know the exact number of elements at compile time, the size will never change, and you want maximum performance without heap allocations.

## Common Built-in Functions (`std::vector`)
```cpp
#include <iostream>
#include <vector>

int main() {
    std::vector<int> vec = {10, 20, 30};

    // 1. push_back(): Add to the end. O(1) amortized.
    vec.push_back(40); // vec: [10, 20, 30, 40]

    // 2. pop_back(): Remove from the end. O(1).
    vec.pop_back();    // vec: [10, 20, 30]

    // 3. front() and back(): Access first and last elements.
    int first = vec.front(); // 10
    int last = vec.back();   // 30

    // 4. size() and capacity()
    int s = vec.size();     // 3
    int c = vec.capacity(); // might be 4 or more depending on resizing

    // 5. empty(): Checks if size is 0. O(1).
    bool isEmpty = vec.empty(); // false

    // 6. insert(): Add at a specific position. O(N) because elements are shifted right.
    vec.insert(vec.begin() + 1, 15); // vec: [10, 15, 20, 30]

    // 7. erase(): Remove from a position. O(N) because elements are shifted left.
    vec.erase(vec.begin() + 1);      // vec: [10, 20, 30]

    // 8. clear(): Removes all elements. Size becomes 0.
    vec.clear();

    return 0;
}
```
