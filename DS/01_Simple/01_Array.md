# Array

## What it is
A collection of elements stored in **contiguous memory**, accessed using an index.
Because memory is contiguous, the address of any element can be calculated directly:

```
address(i) = base_address + (i * size_of_each_element)
```

This is why array access is O(1) — no searching needed, just math.

## Real world analogy
Think of a row of numbered lockers in a hallway. If you know locker #7 is 7 steps
from locker #0, and each locker is the same width, you can walk straight to it
without checking lockers 0-6 first.

## Types
- **Static Array** — size fixed at compile time (`int arr[5];`). Lives on stack.
- **Dynamic Array** — size decided at runtime (`new int[n]` or `std::vector`).
  Grows by allocating a new bigger block and copying old data when full.

## Time Complexity
| Operation          | Static Array | Dynamic Array (vector) |
|---------------------|-------------|--------------------------|
| Access by index      | O(1)        | O(1)                     |
| Search (unsorted)    | O(n)        | O(n)                     |
| Search (sorted, binary)| O(log n)  | O(log n)                 |
| Insert at end         | N/A (fixed) | O(1) amortized           |
| Insert at start/middle| O(n)       | O(n)                     |
| Delete at end          | N/A       | O(1)                     |
| Delete at start/middle | O(n)      | O(n)                     |

## Space Complexity
O(n)

## Why insert/delete at middle is O(n)
Because contiguity must be preserved. If you delete index 2 out of 10 elements,
elements 3-9 must all shift left by one to close the gap.

## When to use
- You need fast random access by index.
- Data size is known or doesn't change much.
- Cache performance matters (contiguous memory = fewer cache misses vs linked list).

## When NOT to use
- Frequent insertions/deletions in the middle → use Linked List instead.
- Size is highly unpredictable and grows huge → dynamic array still works but
  reallocation cost should be considered (amortized O(1) is fine for most cases).


## C++ Implementation

```cpp
// =============================================================
// ARRAY - Implemented from scratch (custom Dynamic Array class)
// Mimics what std::vector does internally, so you understand
// resizing, amortized cost, and manual memory handling.
// =============================================================
#include <iostream>
using namespace std;

class DynamicArray {
private:
    int* data;       // pointer to the actual block of memory on heap
    int capacity;     // how much space is currently allocated
    int currentSize; // how many elements are actually being used

    // Doubles the capacity when array is full.
    // Doubling (not +1 each time) is what makes insertion O(1) amortized,
    // because we don't reallocate on every single insert.
    void resize() {
        int newCapacity = (capacity == 0) ? 1 : capacity * 2;
        int* newData = new int[newCapacity];

        // copy old elements into the new, bigger block
        for (int i = 0; i < currentSize; i++) {
            newData[i] = data[i];
        }

        delete[] data;      // free old memory, avoid leak
        data = newData;
        capacity = newCapacity;
    }

public:
    DynamicArray() {
        capacity = 0;
        currentSize = 0;
        data = nullptr;
    }

    ~DynamicArray() {
        delete[] data; // destructor: always free what you `new`
    }

    // Insert at the end. Amortized O(1).
    void pushBack(int value) {
        if (currentSize == capacity) {
            resize(); // grow only when needed
        }
        data[currentSize] = value;
        currentSize++;
    }

    // Insert at a specific index. O(n) because everything after
    // index must shift right by one to make room.
    void insertAt(int index, int value) {
        if (index < 0 || index > currentSize) {
            cout << "Invalid index\n";
            return;
        }
        if (currentSize == capacity) {
            resize();
        }
        // shift elements to the right, starting from the last one
        // (must go backwards, else we'd overwrite data we still need)
        for (int i = currentSize; i > index; i--) {
            data[i] = data[i - 1];
        }
        data[index] = value;
        currentSize++;
    }

    // Delete element at index. O(n) because elements after it
    // must shift left to close the gap.
    void deleteAt(int index) {
        if (index < 0 || index >= currentSize) {
            cout << "Invalid index\n";
            return;
        }
        for (int i = index; i < currentSize - 1; i++) {
            data[i] = data[i + 1];
        }
        currentSize--;
    }

    // Access by index. O(1) — direct memory address calculation,
    // this is the whole point of an array.
    int get(int index) {
        if (index < 0 || index >= currentSize) {
            cout << "Invalid index\n";
            return -1;
        }
        return data[index];
    }

    // Linear search. O(n) because array isn't sorted, we must
    // check every element in the worst case.
    int search(int value) {
        for (int i = 0; i < currentSize; i++) {
            if (data[i] == value) return i;
        }
        return -1; // not found
    }

    int size() {
        return currentSize;
    }

    void print() {
        for (int i = 0; i < currentSize; i++) {
            cout << data[i] << " ";
        }
        cout << "\n";
    }
};

int main() {
    DynamicArray arr;

    arr.pushBack(10);
    arr.pushBack(20);
    arr.pushBack(30);
    arr.print(); // 10 20 30

    arr.insertAt(1, 15); // insert 15 at index 1
    arr.print(); // 10 15 20 30

    arr.deleteAt(2); // remove index 2 (which is 20)
    arr.print(); // 10 15 30

    cout << "Element at index 1: " << arr.get(1) << "\n"; // 15
    cout << "Search 30: index " << arr.search(30) << "\n"; // 2

    return 0;
}

```

## 🚀 Advanced Systems & Architecture Insights

### 1. CPU Cache Locality & Hardware Prefetching
Arrays are the undisputed king of performance in modern computing, not just because of $O(1)$ math, but because of **Spatial Locality**. When the CPU reads `array[0]`, it doesn't just fetch 4 bytes from RAM. It fetches an entire **Cache Line** (typically 64 bytes) from Main Memory into the ultra-fast L1 Cache. This means `array[1]` through `array[15]` (for 32-bit ints) are instantly available. Furthermore, modern CPUs have a **Hardware Prefetcher** that detects linear access patterns and starts pre-loading the next cache lines before you even ask for them.

### 2. SIMD Vectorization
Because array data is perfectly contiguous, modern compilers can use **SIMD** (Single Instruction, Multiple Data) instructions (like AVX-512). This allows the CPU to process 16 or 32 array elements in a single clock cycle, which is impossible with scattered data structures like Linked Lists.

### 3. Amortized Resizing Factors (1.5x vs 2x)
When dynamic arrays (like `std::vector`) run out of capacity, they reallocate. 
- GCC/Clang use a **2x** growth factor.
- MSVC uses a **1.5x** growth factor.
**Why 1.5x?** A 2x growth factor is mathematically proven to cause memory fragmentation. If you allocate sizes 1, 2, 4, 8, 16... the sum of all previous allocations (15) is never enough to fit the next allocation (16). With a 1.5x factor, you eventually can reuse the previously freed memory chunks, making it much more friendly to the OS memory allocator.

### 4. Page Faults and Virtual Memory
For massive arrays (e.g., gigabytes), allocating the array doesn't actually give you physical RAM immediately (due to OS overcommit). Physical memory is only mapped when you first touch the page (causing a **Minor Page Fault**).

## 🔬 Hardware, Networking & OS Deep Dive

### 1. TLB Misses & Huge Pages
When an array exceeds a few megabytes, iterating through it doesn't just hit cache misses; it hits **TLB (Translation Lookaside Buffer) misses**. The TLB caches virtual-to-physical memory translations. A standard memory page is 4KB. A 400MB array spans 100,000 pages, completely trashing the TLB (which typically holds only 64-1024 entries). 
**Low-Level Fix:** High-performance systems (like Databases or KVM) use **Huge Pages** (2MB or 1GB pages in Linux via `madvise` or `mmap`) to map massive contiguous arrays, dropping TLB misses to near zero.

### 2. Zero-Copy Networking
Because an array is perfectly contiguous physical memory, sending an array over a network socket can use **Zero-Copy** techniques (`sendfile()` or `splice()` in Linux). The OS DMA (Direct Memory Access) controller reads the array directly from RAM into the Network Interface Card (NIC) buffer, completely bypassing the CPU and user-space memory copying.

### 3. Pointer Aliasing & The `restrict` Keyword
In C/C++, if a function takes two array pointers (`int* a, int* b`), the compiler must assume they might overlap in memory (Aliasing). This prevents aggressive loop unrolling and vectorization. By using the `__restrict` keyword (e.g., `int* restrict a`), you promise the hardware they don't overlap, allowing the compiler to emit pure SIMD (AVX2/AVX-512) assembly.

## 👑 Masterclass: Security, Scaling & Metaprogramming

### 1. 🛡️ Security: Buffer Overflows & RCE
Arrays are the #1 source of critical security vulnerabilities in C/C++. If you write to `array[N+1]`, you overwrite whatever happens to be physically next to the array in memory. If the array is on the Stack, you can overwrite the function's **Return Address Pointer**. Attackers inject their own malicious shellcode into the array, then overwrite the return address to point to their shellcode, achieving **Remote Code Execution (RCE)**.
*Defenses:* ASLR (Address Space Layout Randomization), Stack Canaries, and bounds-checking (`std::vector::at()`).

### 2. ⚙️ C++ Metaprogramming: Compile-Time Arrays
With modern C++ `constexpr` and Template Metaprogramming, you can generate lookup tables (e.g., sine waves, prime numbers) entirely during compilation. 
By generating a `std::array` inside a `constexpr` context, the compiler calculates everything and embeds the final array directly into the `.rodata` (Read-Only Data) section of the compiled binary. At runtime, creating the array takes exactly 0 CPU cycles.
