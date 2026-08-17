# Object-Oriented Programming (OOPs) in C++

This file is completely separate from the Data Structures files — it covers
the 4 pillars of OOP plus the core supporting concepts (constructors,
operator overloading, static members, friend functions).

## The 4 Pillars

### 1. Encapsulation
Bundling data (variables) and the methods that operate on that data into a
single unit (class), and restricting direct access to internal details using
access specifiers (`private`, `protected`, `public`).

**Real world analogy**: A capsule medicine — the ingredients are hidden
inside, you interact with it through a defined interface (swallow it), not
by directly manipulating the chemicals inside.

### 2. Abstraction
Hiding complex implementation details and showing only the necessary
features. Achieved using **abstract classes** (classes with at least one
**pure virtual function**, `virtual void func() = 0;`).

**Real world analogy**: Driving a car — you use the steering wheel and
pedals without knowing the internal combustion mechanics.

### 3. Inheritance
A class (child/derived) can acquire properties and behaviors of another
class (parent/base), promoting code reuse.

Types:
- **Single** — one child, one parent.
- **Multilevel** — A → B → C chain.
- **Multiple** — one child, two+ parents (C++ allows this, unlike Java).
- **Hierarchical** — multiple children from one parent.
- **Hybrid** — combination of the above.

### 4. Polymorphism
"Many forms" — same function name behaves differently depending on context.

- **Compile-time (Static) Polymorphism**: Function Overloading, Operator
  Overloading. Resolved by the compiler at compile time based on argument
  types/count.
- **Run-time (Dynamic) Polymorphism**: Function Overriding using `virtual`
  functions. Resolved at runtime based on the actual object type, not the
  pointer/reference type — this is what enables writing generic code that
  works differently for each subclass.

## Supporting Concepts

### Constructors & Destructors
- **Constructor** — special function, same name as class, called
  automatically when an object is created. Used to initialize data.
- **Destructor** — `~ClassName()`, called automatically when object goes
  out of scope. Used to free resources (prevents memory leaks).
- **Copy Constructor** — `ClassName(const ClassName &obj)`, creates a new
  object as a copy of an existing one. Critical to define manually if your
  class manages raw pointers (else you get shallow copy bugs / double-free).
- **`this` pointer** — implicit pointer to the current object, used to
  disambiguate between member variables and parameters with the same name.

### Virtual Functions & Virtual Destructor
- `virtual` keyword tells the compiler: "resolve this function call at
  runtime based on actual object type, not the pointer type" — this is
  how run-time polymorphism actually works under the hood (via a vtable,
  a hidden table of function pointers each object holds a pointer to).
- **Virtual Destructor** — MUST be used if a class will be inherited and
  deleted via a base class pointer, otherwise the derived class's
  destructor never runs → memory leak.

### Friend Function / Friend Class
A function or class NOT part of a class, but explicitly granted access to
its private/protected members. Breaks strict encapsulation deliberately,
usually for operator overloading (like overloading `<<` for `cout`).

### Static Members
`static` variables/functions belong to the CLASS itself, not to any one
object — shared across all instances. E.g. a counter tracking how many
objects have been created.

### Operator Overloading
Redefining what an operator (`+`, `==`, `<<`, etc.) does when used with
objects of your class, making custom types behave like built-in types.

## Time/Space note
OOP concepts don't have a single "Big-O" like data structures do — they're
about code organization, not algorithmic complexity. Performance-wise,
virtual functions add a small runtime overhead (one indirect lookup through
the vtable) compared to a direct/non-virtual function call.


## C++ Implementation

```cpp
// =============================================================
// OOPS - Encapsulation, Abstraction, Inheritance, Polymorphism,
// Constructors/Destructors, Copy Constructor, this pointer,
// Virtual functions + Virtual Destructor, Friend function,
// Static members, Operator Overloading — all in one demo file.
// =============================================================
#include <iostream>
using namespace std;

// -------------------- 1. ENCAPSULATION --------------------
// Data (balance) is private, only accessible through public methods.
// This prevents outside code from setting balance to an invalid value directly.
class BankAccount {
private:
    double balance; // hidden from outside access

public:
    BankAccount(double initialBalance) {
        balance = initialBalance;
    }

    void deposit(double amount) {
        if (amount > 0) balance += amount; // controlled access, validates input
    }

    double getBalance() {
        return balance; // read-only exposure
    }
};

// -------------------- 2. ABSTRACTION --------------------
// Abstract class: has a pure virtual function (= 0), cannot be instantiated
// directly. Forces every derived class to provide its OWN implementation.
class Shape {
public:
    virtual double area() = 0; // pure virtual = abstract method, no body here

    // Virtual destructor: CRITICAL when deleting derived objects through
    // a base class pointer (see main() below) - without this, derived
    // class destructors wouldn't run, causing leaks.
    virtual ~Shape() {
        cout << "Shape destructor called\n";
    }
};

class Circle : public Shape { // -------- 3. INHERITANCE (single) --------
private:
    double radius;

public:
    Circle(double r) : radius(r) {} // constructor initializer list

    // -------------------- 4. POLYMORPHISM (run-time / overriding) --------
    double area() override {
        return 3.14159 * radius * radius;
    }

    ~Circle() {
        cout << "Circle destructor called\n"; // runs because ~Shape() is virtual
    }
};

class Rectangle : public Shape {
private:
    double width, height;

public:
    Rectangle(double w, double h) : width(w), height(h) {}

    double area() override { // same function name, DIFFERENT behavior -> polymorphism
        return width * height;
    }

    ~Rectangle() {
        cout << "Rectangle destructor called\n";
    }
};

// -------------------- COMPILE-TIME POLYMORPHISM (Function Overloading) --------
class Calculator {
public:
    // same function name `add`, different parameter types/counts.
    // Compiler decides which one to call based on arguments AT COMPILE TIME.
    int add(int a, int b) {
        return a + b;
    }
    double add(double a, double b) {
        return a + b;
    }
    int add(int a, int b, int c) {
        return a + b + c;
    }
};

// -------------------- CONSTRUCTOR, DESTRUCTOR, COPY CONSTRUCTOR, `this` --------
class Person {
private:
    string name;
    int* age; // deliberately a raw pointer to demonstrate deep copy need

public:
    // Constructor
    Person(string name, int age) {
        this->name = name;   // `this->name` disambiguates member from parameter
        this->age = new int(age); // allocate on heap
        cout << "Person constructor called for " << this->name << "\n";
    }

    // Copy Constructor - WITHOUT this, C++'s default copy constructor would
    // do a SHALLOW copy (just copy the pointer address), causing both objects
    // to point to the SAME int, and a double-free crash when both destructors run.
    Person(const Person& other) {
        name = other.name;
        age = new int(*other.age); // DEEP copy: allocate new memory, copy the VALUE
        cout << "Person copy constructor called for " << name << "\n";
    }

    void printInfo() {
        cout << name << " is " << *age << " years old\n";
    }

    // Destructor - frees the heap memory we allocated in constructor
    ~Person() {
        cout << "Person destructor called for " << name << "\n";
        delete age;
    }
};

// -------------------- FRIEND FUNCTION --------------------
class Box {
private:
    double length;

public:
    Box(double l) : length(l) {}

    // grants this specific external function access to private members
    friend void printLength(Box b);
};

// NOT a member of Box, but can access Box's private `length` because
// it was declared as a `friend` inside the class.
void printLength(Box b) {
    cout << "Box length (accessed via friend function): " << b.length << "\n";
}

// -------------------- STATIC MEMBERS --------------------
class Counter {
public:
    static int objectCount; // shared across ALL instances, not per-object

    Counter() {
        objectCount++; // every time an object is created, increment the shared counter
    }
};
int Counter::objectCount = 0; // static members must be defined outside the class too

// -------------------- OPERATOR OVERLOADING --------------------
class Vector2D {
public:
    int x, y;

    Vector2D(int x, int y) : x(x), y(y) {}

    // Overload `+` so two Vector2D objects can be added with natural syntax
    Vector2D operator+(const Vector2D& other) {
        return Vector2D(x + other.x, y + other.y);
    }

    void print() {
        cout << "(" << x << ", " << y << ")\n";
    }
};

int main() {
    cout << "--- Encapsulation ---\n";
    BankAccount account(1000);
    account.deposit(500);
    cout << "Balance: " << account.getBalance() << "\n";

    cout << "\n--- Abstraction + Inheritance + Run-time Polymorphism ---\n";
    Shape* shapes[2]; // base class pointer array holding DIFFERENT derived types
    shapes[0] = new Circle(5);
    shapes[1] = new Rectangle(4, 6);

    for (int i = 0; i < 2; i++) {
        // SAME function call `area()`, but resolves to Circle's or Rectangle's
        // version at RUNTIME based on actual object type - this is dynamic
        // polymorphism, made possible by the `virtual` keyword.
        cout << "Area: " << shapes[i]->area() << "\n";
    }
    for (int i = 0; i < 2; i++) {
        delete shapes[i]; // virtual destructor ensures BOTH Shape and derived destructors run
    }

    cout << "\n--- Compile-time Polymorphism (Overloading) ---\n";
    Calculator calc;
    cout << "int add: " << calc.add(2, 3) << "\n";
    cout << "double add: " << calc.add(2.5, 3.5) << "\n";
    cout << "3-arg add: " << calc.add(1, 2, 3) << "\n";

    cout << "\n--- Constructor / Copy Constructor / Destructor / this ---\n";
    Person p1("Akshit", 21);
    Person p2 = p1; // triggers COPY constructor, not assignment
    p1.printInfo();
    p2.printInfo();

    cout << "\n--- Friend Function ---\n";
    Box b(15.5);
    printLength(b);

    cout << "\n--- Static Members ---\n";
    Counter c1, c2, c3;
    cout << "Total Counter objects created: " << Counter::objectCount << "\n"; // 3

    cout << "\n--- Operator Overloading ---\n";
    Vector2D v1(1, 2);
    Vector2D v2(3, 4);
    Vector2D v3 = v1 + v2; // uses our overloaded operator+
    v3.print(); // (4, 6)

    cout << "\n--- End of main, destructors fire automatically below ---\n";
    return 0;
}

```

## 🚀 Advanced Systems & Architecture Insights

### 1. The True Cost of Virtual Functions (Dynamic Dispatch)
Object-Oriented Polymorphism (Virtual Functions) is beautiful for architecture but devastating for raw performance.
1. **Memory Overhead:** Every object gets a hidden 8-byte `vptr` (Virtual Pointer), bloating memory.
2. **Indirection:** Calling a virtual function requires reading the `vptr`, jumping to the V-Table in memory, reading the function address, and jumping to the function code.
3. **Branch Prediction Misses:** The CPU cannot know which function will execute ahead of time. It cannot prefetch the instructions, causing a pipeline stall.
4. **No Inlining:** Because the function address is resolved at runtime, the compiler cannot inline the function, destroying a massive optimization opportunity.

### 2. Devirtualization (LTO)
Modern compilers (GCC/Clang) using Link Time Optimization (LTO) will attempt to perform **Devirtualization**. If the compiler can prove that a specific pointer will only ever point to a `Dog` object, it strips away the V-Table lookup entirely and hardcodes the function call to `Dog::speak()`.

### 3. Data-Oriented Design (DOD) vs OOP
In the Game Development and High-Performance Computing industries, traditional OOP (Arrays of Objects containing their own methods and mixed data) is considered obsolete. 
Instead, engineers use **Data-Oriented Design (Struct of Arrays)**. By organizing data purely based on how the CPU cache consumes it (separating cold data from hot data), and using procedural functions over massive contiguous arrays, DOD systems routinely run 10x to 50x faster than traditional OOP systems.

## 🔬 Hardware, Networking & OS Deep Dive

### 1. Pointer Aliasing and Instruction Level Parallelism (ILP)
Advanced data structures heavily rely on traversing pointers or indices. However, if the compiler cannot mathematically prove that two pointers will never point to the same memory block, it disables **Instruction Level Parallelism (ILP)**. It forces the CPU to execute instructions sequentially instead of simultaneously across its multiple Execution Units (ALUs). Writing data structures with strict `__restrict` pointers or index-based flat arrays guarantees maximum IPC (Instructions Per Clock).

### 2. Virtual Memory Fragmentation & The MMU
When advanced structures allocate and deallocate dynamically sized blocks (like nodes in a Trie or Skip List), the heap becomes a Swiss cheese of free and used blocks. While the OS Virtual Memory maps these fragmented physical pages into seemingly contiguous virtual space, the background CPU MMU (Memory Management Unit) works overtime walking Page Tables. Advanced C++ architectures pre-allocate a massive monolithic slab of virtual memory at startup (`mmap` with `MAP_ANONYMOUS`) and manage it internally to completely eliminate OS-level fragmentation.

## 👑 Masterclass: Security, Scaling & Metaprogramming

### 1. 🛡️ Security: V-Table Hijacking
Because Virtual Functions rely on the hidden V-Table Pointer (`vptr`), they are a massive security risk in C++. If an attacker can exploit a buffer overflow or Use-After-Free to overwrite the `vptr` inside an object, they can make it point to a fake V-Table they constructed in memory. The next time the program calls a virtual function, it jumps to the attacker's shellcode instead.
*Defense:* Modern compilers use **CFI (Control Flow Integrity)**, injecting checks before every indirect virtual call to ensure the target address belongs to a valid, compiler-generated V-Table.

### 2. ⚙️ Metaprogramming: CRTP (Static Polymorphism)
Virtual functions have runtime overhead (dynamic dispatch). What if you want polymorphism with zero overhead?
Enter the **Curiously Recurring Template Pattern (CRTP)**.
```cpp
template <typename Derived>
class Base {
public:
    void interface() { static_cast<Derived*>(this)->implementation(); }
};
class Dog : public Base<Dog> {
public:
    void implementation() { std::cout << "Woof!"; }
};
```
This forces the compiler to resolve the exact function type during compile time (Static Dispatch). There is no V-Table, no `vptr`, and the function is 100% inlined. You get the beautiful architecture of OOP with the raw speed of procedural C.
