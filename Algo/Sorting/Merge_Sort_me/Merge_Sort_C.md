# Merge Sort

## Definition
**What it does:** A divide and conquer algorithm that splits arrays, sorts them, and merges them.

## Identification (Pehchan)
**When to use it / Signature Trait:** Stable sorting requirement; sorting linked lists; O(N log N) guaranteed time.

---

## Information
`Merge Sort` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Merge Sort` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

void merge_sort_on_array(int arr[], int n) {
    // Implement Merge Sort logic for Array
    printf("Executing Merge Sort on Array...\n");
}

int main() {
    int arr[] = {10, 20, 30, 40, 50};
    int n = sizeof(arr)/sizeof(arr[0]);
    merge_sort_on_array(arr, n);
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

void merge_sort_on_linked_list(struct Node* head) {
    // Implement Merge Sort logic for Linked List
    printf("Executing Merge Sort on Linked List...\n");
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

void merge_sort_on_tree(struct TreeNode* root) {
    // Implement Merge Sort logic for Tree
    printf("Executing Merge Sort on Tree...\n");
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
