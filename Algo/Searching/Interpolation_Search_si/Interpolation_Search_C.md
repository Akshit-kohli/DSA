# Interpolation Search

## Definition
**What it does:** Searches for a target element using the Interpolation Search strategy.

## Identification (Pehchan)
**When to use it / Signature Trait:** Dependent on the algorithm properties (e.g. sorted arrays).

---

## Information
`Interpolation Search` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Interpolation Search` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

int interpolation_search_on_array(int arr[], int n, int target) {
    int lo = 0, hi = n - 1;
    while (lo <= hi && target >= arr[lo] && target <= arr[hi]) {
        if (lo == hi) {
            if (arr[lo] == target) return lo;
            return -1;
        }
        int pos = lo + (((double)(hi - lo) / (arr[hi] - arr[lo])) * (target - arr[lo]));
        if (arr[pos] == target) return pos;
        if (arr[pos] < target) lo = pos + 1;
        else hi = pos - 1;
    }
    return -1;
}

int main() {
    int arr[] = {10, 20, 30, 40, 50};
    int n = sizeof(arr)/sizeof(arr[0]);
    int target = 30;
    int result = interpolation_search_on_array(arr, n, target);
    printf("Result of Interpolation Search on Array: %d\n", result);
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

struct Node* interpolation_search_on_linked_list(struct Node* head, int target) { return NULL; }
```

### Tree Implementation
```c
#include <stdio.h>
#include <stdlib.h>

struct TreeNode {
    int data;
    struct TreeNode *left, *right;
};

struct TreeNode* interpolation_search_on_tree(struct TreeNode* root, int target) { return NULL; }
```

## Complexity
- **Time Complexity:** Varies based on the algorithm and data structure.
- **Space Complexity:** Typically O(1) auxiliary space, or O(N) for recursive call stacks.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.

### Negatives:
- Can suffer from performance degradation if used on an incompatible data structure.
