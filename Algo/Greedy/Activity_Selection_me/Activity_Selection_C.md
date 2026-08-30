# Activity Selection

## Definition
**What it does:** Selects the maximum number of non-overlapping activities.

## Identification (Pehchan)
**When to use it / Signature Trait:** Greedy scheduling; maximizing tasks completed.

---

## Information
`Activity Selection` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Activity Selection` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

void activity_selection_on_array(int arr[], int n) {
    // Implement Activity Selection logic for Array
    printf("Executing Activity Selection on Array...\n");
}

int main() {
    int arr[] = {10, 20, 30, 40, 50};
    int n = sizeof(arr)/sizeof(arr[0]);
    activity_selection_on_array(arr, n);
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

void activity_selection_on_linked_list(struct Node* head) {
    // Implement Activity Selection logic for Linked List
    printf("Executing Activity Selection on Linked List...\n");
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

void activity_selection_on_tree(struct TreeNode* root) {
    // Implement Activity Selection logic for Tree
    printf("Executing Activity Selection on Tree...\n");
}
```

## Complexity
- **Time Complexity:** Varies based on the exact structure, typically between O(1) to O(N^2) or O(V+E) for graphs.
- **Space Complexity:** Typically O(1) auxiliary space, or O(N) for recursive call stacks / auxiliary structures.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.
- Can be highly efficient when paired with the right data structure.

### Negatives:
- Can suffer from performance degradation if used on an incompatible data structure.
- Some advanced algorithms have a steep learning curve or high space overhead.
