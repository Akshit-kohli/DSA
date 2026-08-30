# Pancake Sort

## Definition
**What it does:** Sorts an array by repeatedly finding the maximum element in the unsorted prefix and moving it to its target position using only prefix reversals (flips).

## Identification (Pehchan)
**When to use it / Signature Trait:** When the only allowed modification operation is reversing prefixes of the sequence (like flipping a stack of pancakes with a spatula). Used in permutation networks, processor interconnect topologies, and constrained hardware where prefix reversal is a hardware primitive.

---

## Information
`Pancake Sort` is a classic comparison-based sorting algorithm.
- Unlike traditional sorting algorithms that compare and swap arbitrary pairs of elements, Pancake Sort restricts modifications exclusively to reversing a prefix of the array (`0` to `k`).
- The standard algorithm iteratively places the largest unsorted element at the end of the current unsorted prefix using at most 2 flips per element:
  1. Flip the prefix containing the maximum element up to its index, bringing the maximum element to index `0`.
  2. Flip the entire unsorted prefix, moving the maximum element to its correct final position at the end of the prefix.
- Below you'll find complete implementations of how `Pancake Sort` operates on Arrays, Linked Lists, and Trees in standard C.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

// Reverses arr[0 ... k]
void flip(int arr[], int k) {
    int left = 0, right = k;
    while (left < right) {
        int temp = arr[left];
        arr[left] = arr[right];
        arr[right] = temp;
        left++;
        right--;
    }
}

// Returns the index of the maximum element in arr[0 ... n - 1]
int find_max_index(int arr[], int n) {
    int max_idx = 0;
    for (int i = 1; i < n; i++) {
        if (arr[i] > arr[max_idx]) {
            max_idx = i;
        }
    }
    return max_idx;
}

// Pancake Sort on standard C array
void pancake_sort_on_array(int arr[], int n) {
    // Start from the full array and reduce the unsorted prefix one by one
    for (int curr_size = n; curr_size > 1; curr_size--) {
        // Find the index of the maximum element in arr[0 ... curr_size - 1]
        int max_idx = find_max_index(arr, curr_size);

        // Move the maximum element to the end of the current prefix if it isn't already there
        if (max_idx != curr_size - 1) {
            // 1) Flip max element to the front (index 0) if it's not already at index 0
            if (max_idx != 0) {
                flip(arr, max_idx);
            }
            // 2) Flip the current prefix to put the max element at curr_size - 1
            flip(arr, curr_size - 1);
        }
    }
}

void print_array(int arr[], int n) {
    for (int i = 0; i < n; i++) {
        printf("%d ", arr[i]);
    }
    printf("\n");
}

int main() {
    int arr[] = {23, 10, 20, 11, 12, 6, 7};
    int n = sizeof(arr) / sizeof(arr[0]);

    printf("Original Array:\n");
    print_array(arr, n);

    pancake_sort_on_array(arr, n);

    printf("Sorted Array:\n");
    print_array(arr, n);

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

// Reverses the first k nodes of the linked list (prefix reversal)
void reverse_prefix(struct Node** head_ref, int k) {
    if (*head_ref == NULL || k <= 1) return;

    struct Node* prev = NULL;
    struct Node* curr = *head_ref;
    struct Node* next = NULL;
    struct Node* tail_of_reversed = curr;
    int count = 0;

    while (curr != NULL && count < k) {
        next = curr->next;
        curr->next = prev;
        prev = curr;
        curr = next;
        count++;
    }

    tail_of_reversed->next = curr;
    *head_ref = prev;
}

// Finds the index (0-indexed) of the maximum element among the first curr_size nodes
int find_max_node_index(struct Node* head, int curr_size) {
    int max_idx = 0;
    int max_val = head->data;
    struct Node* curr = head;

    for (int i = 0; curr != NULL && i < curr_size; i++) {
        if (curr->data > max_val) {
            max_val = curr->data;
            max_idx = i;
        }
        curr = curr->next;
    }
    return max_idx;
}

// Computes the total length of the linked list
int get_list_length(struct Node* head) {
    int len = 0;
    while (head != NULL) {
        len++;
        head = head->next;
    }
    return len;
}

// Pancake Sort on singly linked list via prefix node reversals
void pancake_sort_on_linked_list(struct Node** head_ref) {
    if (*head_ref == NULL || (*head_ref)->next == NULL) return;

    int n = get_list_length(*head_ref);
    for (int curr_size = n; curr_size > 1; curr_size--) {
        int max_idx = find_max_node_index(*head_ref, curr_size);

        if (max_idx != curr_size - 1) {
            // 1) Flip max element node to head if not already at head
            if (max_idx != 0) {
                reverse_prefix(head_ref, max_idx + 1);
            }
            // 2) Flip entire prefix to place max element node at curr_size position
            reverse_prefix(head_ref, curr_size);
        }
    }
}

void print_list(struct Node* head) {
    while (head != NULL) {
        printf("%d -> ", head->data);
        head = head->next;
    }
    printf("NULL\n");
}

int main() {
    int values[] = {23, 10, 20, 11, 12, 6, 7};
    int n = sizeof(values) / sizeof(values[0]);

    struct Node* head = NULL;
    for (int i = n - 1; i >= 0; i--) {
        struct Node* node = (struct Node*)malloc(sizeof(struct Node));
        node->data = values[i];
        node->next = head;
        head = node;
    }

    printf("Original Linked List:\n");
    print_list(head);

    pancake_sort_on_linked_list(&head);

    printf("Sorted Linked List:\n");
    print_list(head);

    // Free memory
    while (head != NULL) {
        struct Node* temp = head;
        head = head->next;
        free(temp);
    }

    return 0;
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

// Create a new Tree Node
struct TreeNode* new_tree_node(int data) {
    struct TreeNode* node = (struct TreeNode*)malloc(sizeof(struct TreeNode));
    node->data = data;
    node->left = node->right = NULL;
    return node;
}

// Count total nodes in tree
int count_tree_nodes(struct TreeNode* root) {
    if (root == NULL) return 0;
    return 1 + count_tree_nodes(root->left) + count_tree_nodes(root->right);
}

// Flatten tree values into an array using in-order traversal
void collect_tree_values(struct TreeNode* root, int arr[], int* index) {
    if (root == NULL) return;
    collect_tree_values(root->left, arr, index);
    arr[(*index)++] = root->data;
    collect_tree_values(root->right, arr, index);
}

// Rebuild balanced BST from sorted array
struct TreeNode* sorted_array_to_bst(int arr[], int start, int end) {
    if (start > end) return NULL;
    int mid = start + (end - start) / 2;
    struct TreeNode* root = new_tree_node(arr[mid]);
    root->left = sorted_array_to_bst(arr, start, mid - 1);
    root->right = sorted_array_to_bst(arr, mid + 1, end);
    return root;
}

// Pancake sort values and restructure tree into a sorted balanced BST
struct TreeNode* pancake_sort_on_tree(struct TreeNode* root) {
    if (root == NULL) return NULL;

    int n = count_tree_nodes(root);
    int* arr = (int*)malloc(n * sizeof(int));
    int idx = 0;
    collect_tree_values(root, arr, &idx);

    // Sort the collected values using Pancake Sort
    pancake_sort_on_array(arr, n);

    // Reconstruct balanced BST
    struct TreeNode* new_root = sorted_array_to_bst(arr, 0, n - 1);
    free(arr);
    return new_root;
}

// In-order traversal to display sorted tree elements
void inorder_print(struct TreeNode* root) {
    if (root == NULL) return;
    inorder_print(root->left);
    printf("%d ", root->data);
    inorder_print(root->right);
}

// Free tree memory
void free_tree(struct TreeNode* root) {
    if (root == NULL) return;
    free_tree(root->left);
    free_tree(root->right);
    free(root);
}

int main() {
    struct TreeNode* root = new_tree_node(23);
    root->left = new_tree_node(10);
    root->right = new_tree_node(20);
    root->left->left = new_tree_node(11);
    root->left->right = new_tree_node(12);
    root->right->left = new_tree_node(6);
    root->right->right = new_tree_node(7);

    printf("Original Tree (In-order):\n");
    inorder_print(root);
    printf("\n");

    struct TreeNode* sorted_root = pancake_sort_on_tree(root);

    printf("Sorted Balanced BST (In-order):\n");
    inorder_print(sorted_root);
    printf("\n");

    free_tree(root);
    free_tree(sorted_root);
    return 0;
}
```

## Complexity
- **Time Complexity:**
  - **Best Case:** $O(N^2)$ — Standard algorithm performs $O(N^2)$ comparisons to locate maximum elements in each pass (or $O(N)$ if a sortedness check is incorporated).
  - **Average Case:** $O(N^2)$ time with at most $2N - 3$ flip operations.
  - **Worst Case:** $O(N^2)$ time with at most $2N - 3$ flip operations.
- **Space Complexity:**
  - **Array / Linked List:** $O(1)$ auxiliary space (in-place prefix reversals).
  - **Tree:** $O(N)$ auxiliary space for flattened array buffer and recursion stack during BST reconstruction.

## Positives and Negatives
### Positives:
- Operates under strict prefix reversal constraints where arbitrary swaps or random memory writes are disallowed.
- Performs at most $2N - 3$ flips, making it optimal for systems where prefix reversals are cheap hardware primitives.
- In-place algorithm with $O(1)$ auxiliary space on array and linked list structures.

### Negatives:
- Time complexity of $O(N^2)$ makes it significantly slower than $O(N \log N)$ sorting algorithms (e.g., Quick Sort, Merge Sort, Heap Sort) for large datasets.
- Not a stable sort (prefix reversals alter relative orders of equal keys).
- Inefficient for general-purpose applications without prefix reversal constraints.
