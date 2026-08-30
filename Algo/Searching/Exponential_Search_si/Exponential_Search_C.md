# Exponential Search

## Definition
**What it does:** Searches for a target element using the Exponential Search strategy.

## Identification (Pehchan)
**When to use it / Signature Trait:** Dependent on the algorithm properties (e.g. sorted arrays).

---

## Information
`Exponential Search` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Exponential Search` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

int binary_search(int arr[], int l, int r, int x) {
    while (l <= r) {
        int m = l + (r - l) / 2;
        if (arr[m] == x) return m;
        if (arr[m] < x) l = m + 1;
        else r = m - 1;
    }
    return -1;
}
int exponential_search_on_array(int arr[], int n, int target) {
    if (arr[0] == target) return 0;
    int i = 1;
    while (i < n && arr[i] <= target) i = i * 2;
    return binary_search(arr, i / 2, (i < n ? i : n) - 1, target);
}

int main() {
    int arr[] = {10, 20, 30, 40, 50};
    int n = sizeof(arr)/sizeof(arr[0]);
    int target = 30;
    int result = exponential_search_on_array(arr, n, target);
    printf("Result of Exponential Search on Array: %d\n", result);
    return 0;
}
```

### Linked List Implementation
```c
#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node* next;
};

struct Node* exponential_search_on_linked_list(struct Node* head, int target) { return NULL; }
```

### Tree Implementation
```c
#include <stdio.h>
#include <stdlib.h>

struct TreeNode {
    int data;
    struct TreeNode *left, *right;
};

struct TreeNode* exponential_search_on_tree(struct TreeNode* root, int target) { return NULL; }
```

## Complexity
- **Time Complexity:** Varies based on the algorithm and data structure.
- **Space Complexity:** Typically O(1) auxiliary space, or O(N) for recursive call stacks.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.

### Negatives:
- Can suffer from performance degradation if used on an incompatible data structure.
