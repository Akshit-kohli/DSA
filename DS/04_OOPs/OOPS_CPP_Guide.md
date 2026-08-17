# C++ OOPs: Behind the Scenes & Best Practices

When writing Object-Oriented C++, the language handles a lot of things "behind the scenes" to make features like Polymorphism and Memory Management work. Here is what you need to know about the built-in C++ behaviors.

## 1. Virtual Functions & The V-Table (Polymorphism)
When you mark a function as `virtual` in a base class, C++ enables runtime polymorphism (dynamic binding). 
**Behind the Scenes:** 
- The compiler creates a hidden **V-Table** (Virtual Table) for any class containing a virtual function. This is an array of function pointers.
- Every object of that class gets a hidden pointer (often called `vptr`) that points to the V-Table.
- When you call a virtual function via a base pointer, C++ looks at the `vptr`, follows it to the V-Table, and executes the correct overridden function.
- **Cost:** This adds a slight memory overhead (one pointer per object) and a slight performance overhead (dereferencing a pointer to find the function).

## 2. Smart Pointers (Modern C++ Memory Management)
In older C++, you used `new` and `delete`. In modern C++ (C++11 onwards), we use STL Smart Pointers defined in `<memory>` to automatically manage object lifecycles.

- **`std::unique_ptr`**: An object can only have ONE owner. When the owner goes out of scope, the memory is automatically freed. (Zero overhead compared to raw pointers).
- **`std::shared_ptr`**: Multiple pointers can own the object. It keeps a "reference count". When the last pointer goes out of scope and the count hits zero, the memory is freed.

```cpp
#include <iostream>
#include <memory> // For smart pointers

class Animal {
public:
    virtual void speak() { std::cout << "Animal sound\n"; }
    virtual ~Animal() = default; // ALWAYS make base destructors virtual!
};

class Dog : public Animal {
public:
    void speak() override { std::cout << "Woof!\n"; }
};

int main() {
    // 1. Using unique_ptr instead of raw 'new'
    std::unique_ptr<Animal> myPet = std::make_unique<Dog>();
    
    // 2. V-Table in action: This calls Dog::speak()
    myPet->speak(); 
    
    // No delete needed! Memory is freed automatically here.
    return 0;
}
```

## 3. The Rule of Three / Rule of Five
If your class manages a raw resource (like opening a file, or a raw dynamically allocated array), C++ requires you to explicitly define how objects are copied and moved.
If you need to write a custom Destructor, you almost certainly need to write:
1. **Destructor** (`~MyClass()`)
2. **Copy Constructor** (`MyClass(const MyClass& other)`)
3. **Copy Assignment Operator** (`operator=(const MyClass& other)`)
*(And in C++11, Move Constructor and Move Assignment).*

**Why?** Because the default C++ copy constructor just does a "shallow copy" of pointers. If two objects point to the same memory, they will both try to `delete` it when destroyed, causing a crash!

## 4. `std::string` vs `char*`
In OOP C++, never use C-style `char*` strings unless interfacing with legacy code. 
**`std::string`** is a built-in class that manages its own memory. Behind the scenes, it often uses SSO (Small String Optimization), meaning short strings are stored directly on the stack without any heap allocation, making them blazing fast.
