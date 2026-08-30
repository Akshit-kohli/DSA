# Brian Kernighans Algorithm

## Definition
**What it does:** Counts the number of set bits (1s) in a binary representation.

## Identification (Pehchan)
**When to use it / Signature Trait:** Bit manipulation; finding parity; counting bits efficiently.

---

## Information
`Brian Kernighans Algorithm` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Brian Kernighans Algorithm` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

void brian_kernighans_algorithm_on_array(int arr[], int n) {
    printf("Executing Brian Kernighans Algorithm on Array...\n");
    for (int i = 0; i < n; i++) {
        int count = 0;
        int val = arr[i];
        while (val) {
            val &= (val - 1);
            count++;
        }
        printf("%d: %d set bits\n", arr[i], count);
    }
}

int main() {
    int arr[] = {10, 20, 30, 40, 50};
    int n = sizeof(arr)/sizeof(arr[0]);
    brian_kernighans_algorithm_on_array(arr, n);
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

void brian_kernighans_algorithm_on_linked_list(struct Node* head) {
    printf("Executing Brian Kernighans Algorithm on Linked List...\n");
    struct Node* current = head;
    while (current != NULL) {
        int count = 0;
        int val = current->data;
        while (val) {
            val &= (val - 1);
            count++;
        }
        printf("%d: %d set bits\n", current->data, count);
        current = current->next;
    }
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

void brian_kernighans_algorithm_on_tree(struct TreeNode* root) {
    if (root == NULL) return;
    brian_kernighans_algorithm_on_tree(root->left);
    
    int count = 0;
    int val = root->data;
    while (val) {
        val &= (val - 1);
        count++;
    }
    printf("%d: %d set bits\n", root->data, count);
    
    brian_kernighans_algorithm_on_tree(root->right);
}
```

## Complexity
- **Time Complexity:** O(K) per element, where K is the number of set bits. O(N * K) for N elements.
- **Space Complexity:** O(1) auxiliary space, or O(N) for recursive call stacks / auxiliary structures.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.
- Can be highly efficient when paired with the right data structure.

### Negatives:
- Can suffer from performance degradation if used on an incompatible data structure.
- Some advanced algorithms have a steep learning curve or high space overhead.
