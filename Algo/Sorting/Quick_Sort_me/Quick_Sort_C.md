# Quick Sort

## Definition
**What it does:** Picks a pivot and partitions the array into smaller and larger elements.

## Identification (Pehchan)
**When to use it / Signature Trait:** General purpose fast sorting; in-place O(N log N) average time.

---

## Information
`Quick Sort` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Quick Sort` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

void swap(int *a, int *b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}

int partition(int arr[], int low, int high) {
    int pivot = arr[high]; // Choosing the last element as pivot
    int i = low - 1;
    for (int j = low; j < high; j++) {
        if (arr[j] < pivot) {
            i++;
            swap(&arr[i], &arr[j]);
        }
    }
    swap(&arr[i + 1], &arr[high]);
    return (i + 1);
}

void quick_sort(int arr[], int low, int high) {
    if (low < high) {
        int pi = partition(arr, low, high);
        quick_sort(arr, low, pi - 1);
        quick_sort(arr, pi + 1, high);
    }
}

void quick_sort_on_array(int arr[], int n) {
    quick_sort(arr, 0, n - 1);
}

int main() {
    int arr[] = {10, 7, 8, 9, 1, 5};
    int n = sizeof(arr) / sizeof(arr[0]);
    
    printf("Original array: ");
    for (int i = 0; i < n; i++) printf("%d ", arr[i]);
    printf("\n");

    quick_sort_on_array(arr, n);

    printf("Sorted array: ");
    for (int i = 0; i < n; i++) printf("%d ", arr[i]);
    printf("\n");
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

void swap_node_data(struct Node* a, struct Node* b) {
    int temp = a->data;
    a->data = b->data;
    b->data = temp;
}

struct Node* get_tail(struct Node* cur) {
    while (cur != NULL && cur->next != NULL) {
        cur = cur->next;
    }
    return cur;
}

struct Node* partition_list(struct Node* low, struct Node* high) {
    int pivot = high->data;
    struct Node* i = low;
    for (struct Node* j = low; j != high; j = j->next) {
        if (j->data < pivot) {
            swap_node_data(i, j);
            i = i->next;
        }
    }
    swap_node_data(i, high);
    return i;
}

void quick_sort_list_rec(struct Node* low, struct Node* high) {
    if (high != NULL && low != high && low != high->next) {
        struct Node* pi = partition_list(low, high);
        if (pi != low) {
            struct Node* prev = low;
            while (prev->next != pi) {
                prev = prev->next;
            }
            quick_sort_list_rec(low, prev);
        }
        quick_sort_list_rec(pi->next, high);
    }
}

void quick_sort_on_linked_list(struct Node* head) {
    struct Node* tail = get_tail(head);
    quick_sort_list_rec(head, tail);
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

struct TreeNode* create_tree_node(int data) {
    struct TreeNode* node = (struct TreeNode*)malloc(sizeof(struct TreeNode));
    node->data = data;
    node->left = node->right = NULL;
    return node;
}

// In Quick Sort's conceptual tree equivalent (BST), the pivot acts as the root node
struct TreeNode* insert_bst(struct TreeNode* root, int data) {
    if (root == NULL) return create_tree_node(data);
    if (data < root->data)
        root->left = insert_bst(root->left, data);
    else
        root->right = insert_bst(root->right, data);
    return root;
}

void inorder_traversal(struct TreeNode* root) {
    if (root == NULL) return;
    inorder_traversal(root->left);
    printf("%d ", root->data);
    inorder_traversal(root->right);
}

void quick_sort_on_tree(struct TreeNode* root) {
    printf("In-order traversal of BST (Quick Sort pivot tree): ");
    inorder_traversal(root);
    printf("\n");
}
```

## Complexity
- **Time Complexity:**
  - Best Case: $O(N \log N)$
  - Average Case: $O(N \log N)$
  - Worst Case: $O(N^2)$ (occurs when smallest or largest element is consistently chosen as pivot)
- **Space Complexity:**
  - Average Case: $O(\log N)$ auxiliary stack space for recursion
  - Worst Case: $O(N)$

## Positives and Negatives
### Positives:
- In-place algorithm requiring minimal auxiliary memory ($O(\log N)$ stack space).
- Excellent cache locality makes it faster than most sorting algorithms in practice.
- Divide and conquer design is easy to parallelize.

### Negatives:
- Unstable sort (equal keys may not retain their original relative order).
- Degrades to $O(N^2)$ worst-case time complexity if pivot selection is poor on sorted/reverse-sorted inputs.
