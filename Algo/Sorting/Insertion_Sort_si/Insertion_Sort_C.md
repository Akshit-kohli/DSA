# Insertion Sort

## Definition
**What it does:** Builds the sorted array one element at a time by comparing and shifting.

## Identification (Pehchan)
**When to use it / Signature Trait:** Small datasets; nearly sorted data; used as a subroutine in Timsort/Introsort.

---

## Information
`Insertion Sort` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Insertion Sort` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

void insertion_sort_on_array(int arr[], int n) {
    for (int i = 1; i < n; i++) {
        int key = arr[i];
        int j = i - 1;

        // Move elements of arr[0..i-1], that are greater than key,
        // to one position ahead of their current position
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j = j - 1;
        }
        arr[j + 1] = key;
    }
}

int main() {
    int arr[] = {12, 11, 13, 5, 6};
    int n = sizeof(arr) / sizeof(arr[0]);
    insertion_sort_on_array(arr, n);
    printf("Sorted array:\n");
    for (int i = 0; i < n; i++) {
        printf("%d ", arr[i]);
    }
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

// Helper function to insert a node in sorted order into a sorted linked list
void sorted_insert(struct Node** head_ref, struct Node* new_node) {
    if (*head_ref == NULL || (*head_ref)->data >= new_node->data) {
        new_node->next = *head_ref;
        *head_ref = new_node;
    } else {
        struct Node* current = *head_ref;
        while (current->next != NULL && current->next->data < new_node->data) {
            current = current->next;
        }
        new_node->next = current->next;
        current->next = new_node;
    }
}

// Function to sort a singly linked list using insertion sort
struct Node* insertion_sort_on_linked_list(struct Node* head) {
    struct Node* sorted = NULL;
    struct Node* current = head;
    while (current != NULL) {
        struct Node* next = current->next;
        sorted_insert(&sorted, current);
        current = next;
    }
    return sorted;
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

struct TreeNode* create_node(int data) {
    struct TreeNode* node = (struct TreeNode*)malloc(sizeof(struct TreeNode));
    node->data = data;
    node->left = node->right = NULL;
    return node;
}

// Inserts a key into the BST following insertion sort principles
struct TreeNode* insert_node(struct TreeNode* root, int key) {
    if (root == NULL) return create_node(key);
    if (key < root->data)
        root->left = insert_node(root->left, key);
    else
        root->right = insert_node(root->right, key);
    return root;
}

// In-order traversal retrieves elements in sorted order
void inorder_traversal(struct TreeNode* root) {
    if (root != NULL) {
        inorder_traversal(root->left);
        printf("%d ", root->data);
        inorder_traversal(root->right);
    }
}

// Tree-based Insertion Sort (Tree Sort)
struct TreeNode* insertion_sort_on_tree(int arr[], int n) {
    struct TreeNode* root = NULL;
    for (int i = 0; i < n; i++) {
        root = insert_node(root, arr[i]);
    }
    return root;
}
```

## Complexity
- **Time Complexity:**
  - Best Case: $O(N)$ (when array is already sorted)
  - Average Case: $O(N^2)$
  - Worst Case: $O(N^2)$ (when array is reverse sorted)
- **Space Complexity:** $O(1)$ auxiliary space (in-place for array and linked list)

## Positives and Negatives
### Positives:
- Simple and intuitive implementation.
- Efficient for small datasets and nearly sorted arrays (adaptive, $O(N)$ best case).
- Stable sorting algorithm (preserves relative order of equal elements).
- In-place algorithm requiring $O(1)$ auxiliary memory.
- Online algorithm (can sort a list as it receives new elements).

### Negatives:
- Inefficient for large datasets with $O(N^2)$ average and worst-case time complexity.
- Requires many shifts/swaps compared to more advanced algorithms like Quick Sort or Merge Sort.
