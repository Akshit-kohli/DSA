# Linear Search

## Definition
**What it does:** Searches for a target element using the Linear Search strategy.

## Identification (Pehchan)
**When to use it / Signature Trait:** Dependent on the algorithm properties (e.g. sorted arrays).

---

## Information
`Linear Search` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Linear Search` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

int linear_search_on_array(int arr[], int n, int target) {
    for (int i = 0; i < n; i++) {
        if (arr[i] == target) return i;
    }
    return -1;
}

int main() {
    int arr[] = {10, 20, 30, 40, 50};
    int n = sizeof(arr)/sizeof(arr[0]);
    int target = 30;
    int result = linear_search_on_array(arr, n, target);
    printf("Result of Linear Search on Array: %d\n", result);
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

struct Node* linear_search_on_linked_list(struct Node* head, int target) {
    struct Node* current = head;
    while (current != NULL) {
        if (current->data == target) return current;
        current = current->next;
    }
    return NULL;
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

struct TreeNode* linear_search_on_tree(struct TreeNode* root, int target) {
    if (root == NULL) return NULL;
    if (root->data == target) return root;
    struct TreeNode* left_res = linear_search_on_tree(root->left, target);
    if (left_res != NULL) return left_res;
    return linear_search_on_tree(root->right, target);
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
