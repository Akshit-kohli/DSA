# Jump Search

## Definition
**What it does:** Searches for a target element using the Jump Search strategy.

## Identification (Pehchan)
**When to use it / Signature Trait:** Dependent on the algorithm properties (e.g. sorted arrays).

---

## Information
`Jump Search` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Jump Search` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

#include <math.h>
int jump_search_on_array(int arr[], int n, int target) {
    int step = sqrt(n);
    int prev = 0;
    while (arr[(step < n ? step : n) - 1] < target) {
        prev = step;
        step += sqrt(n);
        if (prev >= n) return -1;
    }
    while (arr[prev] < target) {
        prev++;
        if (prev == (step < n ? step : n)) return -1;
    }
    if (arr[prev] == target) return prev;
    return -1;
}

int main() {
    int arr[] = {10, 20, 30, 40, 50};
    int n = sizeof(arr)/sizeof(arr[0]);
    int target = 30;
    int result = jump_search_on_array(arr, n, target);
    printf("Result of Jump Search on Array: %d\n", result);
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

// Jump search is generally for arrays.
struct Node* jump_search_on_linked_list(struct Node* head, int target) {
    return NULL; // Not applicable
}
```

### Tree Implementation
```c
#include <stdio.h>
#include <stdlib.h>

struct TreeNode {
    int data;
    struct TreeNode *left, *right;
};

struct TreeNode* jump_search_on_tree(struct TreeNode* root, int target) {
    return NULL; // Not applicable
}
```

## Complexity
- **Time Complexity:** Varies based on the algorithm and data structure.
- **Space Complexity:** Typically O(1) auxiliary space, or O(N) for recursive call stacks.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.

### Negatives:
- Can suffer from performance degradation if used on an incompatible data structure.
