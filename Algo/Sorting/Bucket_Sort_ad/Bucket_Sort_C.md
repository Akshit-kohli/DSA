# Bucket Sort

## Definition
**What it does:** Distributes elements into a set of buckets, sorts each bucket individually (often using insertion sort), and then concatenates all buckets in order to produce the sorted array.

## Identification (Pehchan)
**When to use it / Signature Trait:** Elements are uniformly distributed over a range (like decimals in `[0.0, 1.0)` or bounded numbers); provides linear $O(N)$ average time complexity.

---

## Information
`Bucket Sort` is a distribution-based sorting algorithm.
- It partitions elements into several buckets based on their values.
- Each bucket is sorted independently (typically using insertion sort or linked list insertion) and then merged back into the final collection.
- Below you'll find complete implementations of how `Bucket Sort` operates on Arrays, Linked Lists, and Trees in standard C.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

// Node structure for bucket linked list
struct Node {
    float data;
    struct Node* next;
};

// Function to insert element into bucket in sorted order (Insertion Sort)
void sorted_insert(struct Node** head_ref, float val) {
    struct Node* new_node = (struct Node*)malloc(sizeof(struct Node));
    new_node->data = val;
    new_node->next = NULL;

    if (*head_ref == NULL || (*head_ref)->data >= val) {
        new_node->next = *head_ref;
        *head_ref = new_node;
    } else {
        struct Node* current = *head_ref;
        while (current->next != NULL && current->next->data < val) {
            current = current->next;
        }
        new_node->next = current->next;
        current->next = new_node;
    }
}

// Bucket Sort for floating point array
void bucket_sort_on_array(float arr[], int n) {
    if (n <= 1) return;

    // 1) Find min and max values in the array
    float min_val = arr[0], max_val = arr[0];
    for (int i = 1; i < n; i++) {
        if (arr[i] < min_val) min_val = arr[i];
        if (arr[i] > max_val) max_val = arr[i];
    }

    float range = max_val - min_val;
    if (range == 0.0f) return; // All elements are equal

    // 2) Create n empty buckets
    struct Node** buckets = (struct Node**)calloc(n, sizeof(struct Node*));
    if (!buckets) return;

    // 3) Distribute array elements into appropriate buckets
    for (int i = 0; i < n; i++) {
        int bucket_idx = (int)(((arr[i] - min_val) / range) * (n - 1));
        if (bucket_idx >= n) bucket_idx = n - 1;
        if (bucket_idx < 0) bucket_idx = 0;
        sorted_insert(&buckets[bucket_idx], arr[i]);
    }

    // 4) Concatenate all buckets back into arr[] and free memory
    int index = 0;
    for (int i = 0; i < n; i++) {
        struct Node* current = buckets[i];
        while (current != NULL) {
            arr[index++] = current->data;
            struct Node* temp = current;
            current = current->next;
            free(temp);
        }
    }

    free(buckets);
}

void print_array(float arr[], int n) {
    for (int i = 0; i < n; i++) {
        printf("%.4f ", arr[i]);
    }
    printf("\n");
}

int main() {
    float arr[] = {0.897f, 0.565f, 0.656f, 0.1234f, 0.665f, 0.3434f, 0.4321f};
    int n = sizeof(arr) / sizeof(arr[0]);

    printf("Original Array:\n");
    print_array(arr, n);

    bucket_sort_on_array(arr, n);

    printf("Sorted Array:\n");
    print_array(arr, n);

    return 0;
}
```

### Linked List Implementation
```c
#include <stdio.h>
#include <stdlib.h>
#include <float.h>

struct Node {
    float data;
    struct Node* next;
};

// Helper function to insert a node into a bucket in sorted order
void insert_sorted_node(struct Node** head_ref, struct Node* node_to_insert) {
    if (*head_ref == NULL || (*head_ref)->data >= node_to_insert->data) {
        node_to_insert->next = *head_ref;
        *head_ref = node_to_insert;
    } else {
        struct Node* current = *head_ref;
        while (current->next != NULL && current->next->data < node_to_insert->data) {
            current = current->next;
        }
        node_to_insert->next = current->next;
        current->next = node_to_insert;
    }
}

// Bucket Sort directly on a singly linked list
void bucket_sort_on_linked_list(struct Node** head_ref) {
    if (*head_ref == NULL || (*head_ref)->next == NULL) return;

    // 1) Find total count, min and max values
    int count = 0;
    float min_val = FLT_MAX, max_val = -FLT_MAX;
    struct Node* curr = *head_ref;
    while (curr != NULL) {
        if (curr->data < min_val) min_val = curr->data;
        if (curr->data > max_val) max_val = curr->data;
        count++;
        curr = curr->next;
    }

    if (min_val == max_val) return; // All elements identical

    // 2) Allocate buckets
    int num_buckets = count;
    struct Node** buckets = (struct Node**)calloc(num_buckets, sizeof(struct Node*));
    if (!buckets) return;

    // 3) Distribute nodes into buckets
    curr = *head_ref;
    while (curr != NULL) {
        struct Node* next = curr->next;
        curr->next = NULL;

        int bucket_idx = (int)(((curr->data - min_val) / (max_val - min_val)) * (num_buckets - 1));
        if (bucket_idx >= num_buckets) bucket_idx = num_buckets - 1;
        if (bucket_idx < 0) bucket_idx = 0;

        insert_sorted_node(&buckets[bucket_idx], curr);
        curr = next;
    }

    // 4) Concatenate buckets into a single sorted linked list
    struct Node* new_head = NULL;
    struct Node* tail = NULL;

    for (int i = 0; i < num_buckets; i++) {
        if (buckets[i] != NULL) {
            if (new_head == NULL) {
                new_head = buckets[i];
            } else {
                tail->next = buckets[i];
            }
            tail = buckets[i];
            while (tail->next != NULL) {
                tail = tail->next;
            }
        }
    }

    *head_ref = new_head;
    free(buckets);
}

void print_list(struct Node* node) {
    while (node != NULL) {
        printf("%.4f -> ", node->data);
        node = node->next;
    }
    printf("NULL\n");
}

int main() {
    float values[] = {0.78f, 0.17f, 0.39f, 0.26f, 0.72f, 0.94f, 0.21f};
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

    bucket_sort_on_linked_list(&head);

    printf("Sorted Linked List:\n");
    print_list(head);

    // Free list memory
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
    float data;
    struct TreeNode *left, *right;
};

// Create a new Tree Node
struct TreeNode* new_tree_node(float data) {
    struct TreeNode* node = (struct TreeNode*)malloc(sizeof(struct TreeNode));
    node->data = data;
    node->left = node->right = NULL;
    return node;
}

// Count total nodes in tree
int count_nodes(struct TreeNode* root) {
    if (root == NULL) return 0;
    return 1 + count_nodes(root->left) + count_nodes(root->right);
}

// Flatten tree values into an array
void collect_tree_values(struct TreeNode* root, float arr[], int* index) {
    if (root == NULL) return;
    collect_tree_values(root->left, arr, index);
    arr[(*index)++] = root->data;
    collect_tree_values(root->right, arr, index);
}

// Rebuild balanced BST from sorted array
struct TreeNode* sorted_array_to_bst(float arr[], int start, int end) {
    if (start > end) return NULL;
    int mid = start + (end - start) / 2;
    struct TreeNode* root = new_tree_node(arr[mid]);
    root->left = sorted_array_to_bst(arr, start, mid - 1);
    root->right = sorted_array_to_bst(arr, mid + 1, end);
    return root;
}

// Bucket sort values and restructure tree into a sorted balanced BST
struct TreeNode* bucket_sort_on_tree(struct TreeNode* root) {
    if (root == NULL) return NULL;

    int n = count_nodes(root);
    float* arr = (float*)malloc(n * sizeof(float));
    int idx = 0;
    collect_tree_values(root, arr, &idx);

    // Sort the collected values using Bucket Sort
    bucket_sort_on_array(arr, n);

    // Reconstruct balanced BST
    struct TreeNode* new_root = sorted_array_to_bst(arr, 0, n - 1);
    free(arr);
    return new_root;
}

// In-order traversal to display sorted tree elements
void inorder_print(struct TreeNode* root) {
    if (root == NULL) return;
    inorder_print(root->left);
    printf("%.4f ", root->data);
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
    struct TreeNode* root = new_tree_node(0.45f);
    root->left = new_tree_node(0.89f);
    root->right = new_tree_node(0.12f);
    root->left->left = new_tree_node(0.67f);
    root->right->left = new_tree_node(0.34f);

    printf("Original Tree (In-order):\n");
    inorder_print(root);
    printf("\n");

    struct TreeNode* sorted_root = bucket_sort_on_tree(root);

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
  - **Best Case:** $O(N + K)$ — When elements are uniformly distributed across $K$ buckets.
  - **Average Case:** $O(N + K)$ (linear $O(N)$ when $K \approx N$).
  - **Worst Case:** $O(N^2)$ — When all elements fall into a single bucket and are sorted with insertion sort.
- **Space Complexity:** $O(N + K)$ auxiliary space to maintain buckets and links.

## Positives and Negatives
### Positives:
- Linear time $O(N)$ average complexity when elements are uniformly distributed.
- Stable sort (preserves relative order of duplicate elements).
- Naturally parallelizable across independent buckets.

### Negatives:
- Degrades to $O(N^2)$ worst-case performance when elements are heavily clustered.
- Requires additional auxiliary memory for bucket allocations.
- Requires knowledge of data bounds (`min` and `max`) and uniformity for optimal distribution.
