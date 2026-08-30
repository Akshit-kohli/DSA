# Radix Sort in C++

## Definition & Identification
- **Definition:** Sorts numbers digit by digit starting from the least significant digit (LSD) to the most significant digit (MSD) using a stable intermediate sorting algorithm.
- **Pehchan (When to use):** Sorting large collections of integers or fixed-length strings in linear $O(d \times N)$ time without comparison operators.

---

## Array Implementation

**Question:** How would you implement or utilize `Radix Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

// Stable Counting Sort subroutine for a specific digit place (exp = 1, 10, 100, ...)
void countingSortByDigit(vector<int>& arr, int exp) {
    int n = static_cast<int>(arr.size());
    vector<int> output(n);
    vector<int> count(10, 0);

    // Store count of occurrences in count[]
    for (int i = 0; i < n; i++) {
        int digit = (arr[i] / exp) % 10;
        count[digit]++;
    }

    // Transform count into prefix sums for cumulative indices
    for (int i = 1; i < 10; i++) {
        count[i] += count[i - 1];
    }

    // Build the output array (traverse backwards to maintain stability)
    for (int i = n - 1; i >= 0; i--) {
        int digit = (arr[i] / exp) % 10;
        output[count[digit] - 1] = arr[i];
        count[digit]--;
    }

    arr = std::move(output);
}

// LSD Radix Sort using std::vector and STL algorithms
void radixSortArray(vector<int>& arr) {
    if (arr.empty()) return;
    int maxVal = *max_element(arr.begin(), arr.end());

    // Run counting sort for each digit place
    for (int exp = 1; maxVal / exp > 0; exp *= 10) {
        countingSortByDigit(arr, exp);
    }
}

void run_Radix_Sort_Array() {
    vector<int> data = {170, 45, 75, 90, 802, 24, 2, 66};
    cout << "Original Array: ";
    for (int x : data) cout << x << " ";
    cout << "\n";

    radixSortArray(data);

    cout << "Sorted Array using Radix Sort: ";
    for (int x : data) cout << x << " ";
    cout << "\n";
}

int main() {
    run_Radix_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Radix Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <array>
#include <algorithm>

using namespace std;

// Radix Sort on std::list using std::list::splice for O(1) node transfers
void radixSortLinkedList(list<int>& dataList) {
    if (dataList.size() <= 1) return;

    int maxVal = *max_element(dataList.begin(), dataList.end());

    for (int exp = 1; maxVal / exp > 0; exp *= 10) {
        array<list<int>, 10> buckets;

        // Distribute elements into 10 buckets using std::list::splice (zero node copies/allocations)
        while (!dataList.empty()) {
            int val = dataList.front();
            int digit = (val / exp) % 10;
            buckets[digit].splice(buckets[digit].end(), dataList, dataList.begin());
        }

        // Concatenate buckets back into dataList in order (0-9)
        for (int d = 0; d < 10; ++d) {
            dataList.splice(dataList.end(), buckets[d]);
        }
    }
}

void run_Radix_Sort_LinkedList() {
    list<int> dataList = {170, 45, 75, 90, 802, 24, 2, 66};
    cout << "Original List: ";
    for (int x : dataList) cout << x << " ";
    cout << "\n";

    radixSortLinkedList(dataList);

    cout << "Sorted List using Radix Sort: ";
    for (int x : dataList) cout << x << " ";
    cout << "\n";
}
```

## Tree Implementation

**Question:** Demonstrate `Radix Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <array>
#include <memory>
#include <algorithm>

using namespace std;

// Radix Tree (Digit Trie) Node for MSD Radix Sort
struct RadixTrieNode {
    array<unique_ptr<RadixTrieNode>, 10> children;
    int count = 0;
    int value = 0;
    bool isEnd = false;
};

// Tree-based Radix Sort (MSD Radix Trie)
class RadixTreeSort {
private:
    unique_ptr<RadixTrieNode> root;
    int maxDigits;

    int getMaxDigits(const vector<int>& nums) {
        if (nums.empty()) return 0;
        int maxVal = *max_element(nums.begin(), nums.end());
        int digits = 0;
        if (maxVal == 0) return 1;
        while (maxVal > 0) {
            digits++;
            maxVal /= 10;
        }
        return digits;
    }

    void insert(int num) {
        RadixTrieNode* curr = root.get();
        int divisor = 1;
        for (int i = 1; i < maxDigits; i++) divisor *= 10;

        for (int i = 0; i < maxDigits; i++) {
            int digit = (num / divisor) % 10;
            if (!curr->children[digit]) {
                curr->children[digit] = make_unique<RadixTrieNode>();
            }
            curr = curr->children[digit].get();
            divisor /= 10;
        }
        curr->isEnd = true;
        curr->value = num;
        curr->count++;
    }

    void collectInOrder(const RadixTrieNode* node, vector<int>& sorted) {
        if (!node) return;
        if (node->isEnd) {
            for (int i = 0; i < node->count; i++) {
                sorted.push_back(node->value);
            }
        }
        for (int d = 0; d < 10; d++) {
            if (node->children[d]) {
                collectInOrder(node->children[d].get(), sorted);
            }
        }
    }

public:
    RadixTreeSort() : root(make_unique<RadixTrieNode>()), maxDigits(0) {}

    vector<int> sort(const vector<int>& nums) {
        if (nums.empty()) return {};
        maxDigits = getMaxDigits(nums);
        root = make_unique<RadixTrieNode>();

        for (int num : nums) {
            insert(num);
        }

        vector<int> sorted;
        sorted.reserve(nums.size());
        collectInOrder(root.get(), sorted);
        return sorted;
    }
};

void run_Radix_Sort_Tree() {
    vector<int> data = {170, 45, 75, 90, 802, 24, 2, 66};
    cout << "Original Tree Data: ";
    for (int x : data) cout << x << " ";
    cout << "\n";

    RadixTreeSort treeSorter;
    vector<int> sorted = treeSorter.sort(data);

    cout << "Sorted using Radix Tree (Trie): ";
    for (int x : sorted) cout << x << " ";
    cout << "\n";
}
```
