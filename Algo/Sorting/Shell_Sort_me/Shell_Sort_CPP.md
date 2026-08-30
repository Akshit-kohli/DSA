# Shell Sort in C++

## Definition & Identification
- **Definition:** An optimization of insertion sort that compares elements far apart using diminishing gap sequences.
- **Pehchan (When to use):** Medium-sized datasets; embedded systems or memory-constrained environments where in-place sorting without recursion stack overhead is required.

---

## Array Implementation

**Question:** How would you implement or utilize `Shell Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

// Shell Sort implementation on std::vector using C++ templates
template <typename T>
void shell_sort(vector<T>& arr) {
    int n = arr.size();
    
    // Start with a large gap, then reduce the gap
    for (int gap = n / 2; gap > 0; gap /= 2) {
        // Perform a gapped insertion sort for this gap size
        for (int i = gap; i < n; ++i) {
            T temp = arr[i];
            int j;
            for (j = i; j >= gap && arr[j - gap] > temp; j -= gap) {
                arr[j] = arr[j - gap];
            }
            arr[j] = temp;
        }
    }
}

void run_Shell_Sort_Array() {
    vector<int> data = {64, 34, 25, 12, 22, 11, 90, 5};

    cout << "Original Vector: ";
    for (int val : data) cout << val << " ";
    cout << endl;

    shell_sort(data);

    cout << "Sorted Vector (Shell Sort): ";
    for (int val : data) cout << val << " ";
    cout << endl;
}

int main() {
    run_Shell_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Shell Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <vector>
#include <algorithm>

using namespace std;

// Adapting Shell Sort for std::list
// Since std::list does not provide O(1) random-access iterators needed for gapped jumps,
// elements are loaded into a vector, sorted via Shell Sort, and reassigned back.
void shell_sort_list(list<int>& lst) {
    if (lst.size() <= 1) return;

    vector<int> vec(lst.begin(), lst.end());
    int n = vec.size();

    for (int gap = n / 2; gap > 0; gap /= 2) {
        for (int i = gap; i < n; ++i) {
            int temp = vec[i];
            int j;
            for (j = i; j >= gap && vec[j - gap] > temp; j -= gap) {
                vec[j] = vec[j - gap];
            }
            vec[j] = temp;
        }
    }

    // Assign sorted sequence back to std::list
    lst.assign(vec.begin(), vec.end());
}

void run_Shell_Sort_LinkedList() {
    list<int> dataList = {45, 12, 89, 34, 7, 23};

    cout << "Original List: ";
    for (int val : dataList) cout << val << " ";
    cout << endl;

    shell_sort_list(dataList);

    cout << "Sorted List (Shell Sort): ";
    for (int val : dataList) cout << val << " ";
    cout << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Shell Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <set> // Using std::set as an inbuilt balanced Binary Search Tree (Red-Black Tree)
#include <algorithm>

using namespace std;

// Helper Shell Sort function
void shell_sort(vector<int>& arr) {
    int n = arr.size();
    for (int gap = n / 2; gap > 0; gap /= 2) {
        for (int i = gap; i < n; ++i) {
            int temp = arr[i];
            int j;
            for (j = i; j >= gap && arr[j - gap] > temp; j -= gap) {
                arr[j] = arr[j - gap];
            }
            arr[j] = temp;
        }
    }
}

void run_Shell_Sort_Tree() {
    // Unordered collection of elements to be organized into a Tree structure
    vector<int> rawData = {45, 12, 89, 34, 7, 23, 50};

    cout << "Raw Input Elements: ";
    for (int val : rawData) cout << val << " ";
    cout << endl;

    // Apply Shell Sort on elements
    shell_sort(rawData);

    cout << "Shell-Sorted Elements: ";
    for (int val : rawData) cout << val << " ";
    cout << endl;

    // Insert sorted elements into STL balanced Binary Search Tree (std::set)
    set<int> bst(rawData.begin(), rawData.end());

    cout << "Inorder Traversal of Balanced BST (std::set): ";
    for (int val : bst) {
        cout << val << " ";
    }
    cout << endl;
}
```
