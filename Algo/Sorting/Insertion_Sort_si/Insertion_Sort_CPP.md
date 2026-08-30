# Insertion Sort in C++

## Definition & Identification
- **Definition:** Builds the sorted array one element at a time by comparing and shifting.
- **Pehchan (When to use):** Small datasets; nearly sorted data; used as a subroutine in Timsort/Introsort.

---

## Array Implementation

**Question:** How would you implement or utilize `Insertion Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

// Standard manual Insertion Sort
void insertion_sort(vector<int>& arr) {
    int n = arr.size();
    for (int i = 1; i < n; ++i) {
        int key = arr[i];
        int j = i - 1;
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            --j;
        }
        arr[j + 1] = key;
    }
}

// STL-idiomatic Insertion Sort using std::upper_bound and std::rotate
void insertion_sort_stl(vector<int>& arr) {
    for (auto it = arr.begin(); it != arr.end(); ++it) {
        auto const insertion_point = upper_bound(arr.begin(), it, *it);
        rotate(insertion_point, it, it + 1);
    }
}

void run_Insertion_Sort_Array() {
    vector<int> data = {12, 11, 13, 5, 6};
    
    // Using STL insertion sort (upper_bound + rotate)
    insertion_sort_stl(data);
    
    cout << "Sorted Array: ";
    for (int x : data) {
        cout << x << " ";
    }
    cout << endl;
}

int main() {
    run_Insertion_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Insertion Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <algorithm>

using namespace std;

// Insertion sort on std::list leveraging std::list::splice for O(1) node relocation
void insertion_sort_list(list<int>& lst) {
    for (auto it = lst.begin(); it != lst.end(); ) {
        // Find position where *it should be inserted in the sorted prefix
        auto pos = lst.begin();
        while (pos != it && *pos <= *it) {
            ++pos;
        }
        if (pos != it) {
            auto next_it = std::next(it);
            lst.splice(pos, lst, it); // Moves the node directly without copying
            it = next_it;
        } else {
            ++it;
        }
    }
}

void run_Insertion_Sort_LinkedList() {
    list<int> dataList = {12, 11, 13, 5, 6};
    insertion_sort_list(dataList);
    
    cout << "Sorted Linked List: ";
    for (int x : dataList) {
        cout << x << " ";
    }
    cout << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Insertion Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set> // Using std::multiset as a Binary Search Tree (Red-Black Tree)
#include <vector>

using namespace std;

// Tree Sort: repeatedly inserting elements into a BST maintains sorted order (O(log N) per element)
void run_Insertion_Sort_Tree() {
    vector<int> rawData = {12, 11, 13, 5, 6};
    multiset<int> bst;
    
    for (int val : rawData) {
        bst.insert(val); // Insertion into self-balancing BST
    }
    
    cout << "Sorted Tree elements: ";
    for (int val : bst) {
        cout << val << " ";
    }
    cout << endl;
}
```
