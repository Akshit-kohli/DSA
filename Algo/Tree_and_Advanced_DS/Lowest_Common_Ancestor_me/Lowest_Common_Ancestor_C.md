# Lowest Common Ancestor

## Definition
**What it does:** Finds the lowest node in a tree that is an ancestor of two given nodes.

## Identification (Pehchan)
**When to use it / Signature Trait:** Tree queries; distance between two nodes in a tree.

---

## Information
`Lowest Common Ancestor` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Lowest Common Ancestor` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

void lowest_common_ancestor_on_array(int arr[], int n) {
    // Implement Lowest Common Ancestor logic for Array
    printf("Executing Lowest Common Ancestor on Array...\n");
}

int main() {
    int arr[] = {10, 20, 30, 40, 50};
    int n = sizeof(arr)/sizeof(arr[0]);
    lowest_common_ancestor_on_array(arr, n);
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

void lowest_common_ancestor_on_linked_list(struct Node* head) {
    // Implement Lowest Common Ancestor logic for Linked List
    printf("Executing Lowest Common Ancestor on Linked List...\n");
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

void lowest_common_ancestor_on_tree(struct TreeNode* root) {
    // Implement Lowest Common Ancestor logic for Tree
    printf("Executing Lowest Common Ancestor on Tree...\n");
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
