# C++ STL: `std::stack`

## What is it?
`std::stack` is a built-in LIFO (Last-In, First-Out) data structure in C++. It is called a "Container Adapter."

## Behind the Scenes
`std::stack` is not a brand new data structure from scratch. It is an **adapter**. This means it wraps around an existing container (like `std::deque`, `std::vector`, or `std::list`) and restricts how you can interact with it. 
By default, `std::stack` uses `std::deque` (a double-ended queue) behind the scenes. It only exposes `push()`, `pop()`, and `top()`, effectively hiding all other capabilities (like inserting in the middle) to enforce the strict LIFO rule.

## When to use what?
- Use **`std::stack`** whenever you need LIFO behavior (e.g., Undo mechanisms, DFS (Depth First Search), matching parentheses, or evaluating post-fix expressions). 
- It communicates your intent clearly to other programmers that "this collection will only be used as a stack."

## Common Built-in Functions
```cpp
#include <iostream>
#include <stack>

int main() {
    std::stack<int> s;

    // 1. push(): Add element to the top. O(1).
    s.push(10);
    s.push(20);
    s.push(30);
    // Stack is now: 30 (top), 20, 10 (bottom)

    // 2. top(): Look at the top element without removing it. O(1).
    int topElement = s.top(); // 30

    // 3. pop(): Remove the top element. O(1). 
    // IMPORTANT: pop() in C++ does NOT return the element! It just removes it.
    s.pop(); // Removes 30. Stack is now: 20, 10

    // 4. size(): Number of elements. O(1).
    int numElements = s.size(); // 2

    // 5. empty(): True if stack is empty. O(1).
    bool isEmpty = s.empty(); // false

    // Iterating through a stack (You can't do this easily!)
    // A stack doesn't allow iterating from start to finish. 
    // You have to pop elements to see the ones underneath:
    while (!s.empty()) {
        std::cout << s.top() << " ";
        s.pop(); 
    }
    // Now the stack is empty!

    return 0;
}
```
