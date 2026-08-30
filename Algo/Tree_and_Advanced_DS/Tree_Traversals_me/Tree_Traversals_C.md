# Tree Traversals

## Definition
**What it does:** Inorder, Preorder, and Postorder traversal of trees.

## Identification (Pehchan)
**When to use it / Signature Trait:** Reading tree data; flattening trees; evaluating expression trees.

---

## Information
`Tree Traversals` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Tree Traversals` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

void tree_traversals_on_array(int arr[], int n) {
    // Implement Tree Traversals logic for Array
    printf("Executing Tree Traversals on Array...\n");
}

int main() {
    int arr[] = {10, 20, 30, 40, 50};
    int n = sizeof(arr)/sizeof(arr[0]);
    tree_traversals_on_array(arr, n);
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

void tree_traversals_on_linked_list(struct Node* head) {
    // Implement Tree Traversals logic for Linked List
    printf("Executing Tree Traversals on Linked List...\n");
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

void tree_traversals_on_tree(struct TreeNode* root) {
    // Implement Tree Traversals logic for Tree
    printf("Executing Tree Traversals on Tree...\n");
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
