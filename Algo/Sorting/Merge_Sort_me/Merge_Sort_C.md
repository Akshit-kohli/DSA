# Merge Sort

## Definition
**What it does:** A divide-and-conquer algorithm that recursively divides an array or list into two halves, sorts each half recursively, and merges the two sorted halves into a single sorted collection.

## Identification (Pehchan)
**When to use it / Signature Trait:** 
- **Stability Required:** Preserves the relative order of duplicate elements.
- **Linked Lists:** Optimal sorting algorithm for singly/doubly linked lists ($O(N \log N)$ time, $O(1)$ extra pointer manipulation space).
- **Guaranteed Worst-Case Time:** Guarantees $O(N \log N)$ worst-case time complexity, unlike Quick Sort which can degrade to $O(N^2)$.
- **External Sorting:** Suitable for sorting huge datasets stored on disk/external storage where data must be streamed in chunks.

---

## Information
`Merge Sort` is a classic divide-and-conquer algorithm in computer science.
- It operates on various data structures to yield sorted output.
- Below you'll find complete standard C implementations of how `Merge Sort` is applied to Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

// Merge two subarrays: arr[left..mid] and arr[mid+1..right]
void merge(int arr[], int left, int mid, int right) {
    int n1 = mid - left + 1;
    int n2 = right - mid;

    // Allocate temporary arrays
    int* L = (int*)malloc(n1 * sizeof(int));
    int* R = (int*)malloc(n2 * sizeof(int));

    // Copy data to temporary arrays
    for (int i = 0; i < n1; i++)
        L[i] = arr[left + i];
    for (int j = 0; j < n2; j++)
        R[j] = arr[mid + 1 + j];

    // Merge temp arrays back into arr[left..right]
    int i = 0, j = 0, k = left;
    while (i < n1 && j < n2) {
        if (L[i] <= R[j]) { // '<=' ensures algorithm stability
            arr[k] = L[i];
            i++;
        } else {
            arr[k] = R[j];
            j++;
        }
        k++;
    }

    // Copy remaining elements of L[], if any
    while (i < n1) {
        arr[k] = L[i];
        i++;
        k++;
    }

    // Copy remaining elements of R[], if any
    while (j < n2) {
        arr[k] = R[j];
        j++;
        k++;
    }

    // Free allocated temporary memory
    free(L);
    free(R);
}

// Recursive helper function for merge sort
void merge_sort_helper(int arr[], int left, int right) {
    if (left < right) {
        int mid = left + (right - left) / 2;

        // Sort left and right halves
        merge_sort_helper(arr, left, mid);
        merge_sort_helper(arr, mid + 1, right);

        // Merge sorted halves
        merge(arr, left, mid, right);
    }
}

// Public API function to sort an array
void merge_sort_on_array(int arr[], int n) {
    if (n > 1) {
        merge_sort_helper(arr, 0, n - 1);
    }
}

// Helper function to print an array
void print_array(int arr[], int size) {
    for (int i = 0; i < size; i++) {
        printf("%d ", arr[i]);
    }
    printf("\n");
}

int main() {
    int arr[] = {38, 27, 43, 3, 9, 82, 10};
    int n = sizeof(arr) / sizeof(arr[0]);

    printf("Original Array: ");
    print_array(arr, n);

    merge_sort_on_array(arr, n);

    printf("Sorted Array:   ");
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

// Function to merge two sorted linked lists
struct Node* sorted_merge(struct Node* a, struct Node* b) {
    if (a == NULL) return b;
    if (b == NULL) return a;

    struct Node* result = NULL;
    if (a->data <= b->data) {
        result = a;
        result->next = sorted_merge(a->next, b);
    } else {
        result = b;
        result->next = sorted_merge(a, b->next);
    }
    return result;
}

// Split the linked list into two halves using Fast & Slow pointer approach
void split_list(struct Node* source, struct Node** front_ref, struct Node** back_ref) {
    struct Node* fast;
    struct Node* slow;
    slow = source;
    fast = source->next;

    // Advance 'fast' two nodes, and advance 'slow' one node
    while (fast != NULL) {
        fast = fast->next;
        if (fast != NULL) {
            slow = slow->next;
            fast = fast->next;
        }
    }

    *front_ref = source;
    *back_ref = slow->next;
    slow->next = NULL; // Terminate first half
}

// Merge Sort on Linked List
void merge_sort_on_linked_list(struct Node** head_ref) {
    struct Node* head = *head_ref;
    struct Node* a;
    struct Node* b;

    // Base case: length 0 or 1
    if ((head == NULL) || (head->next == NULL)) {
        return;
    }

    // Split head into 'a' and 'b' sublists
    split_list(head, &a, &b);

    // Recursively sort the sublists
    merge_sort_on_linked_list(&a);
    merge_sort_on_linked_list(&b);

    // Merge the two sorted lists
    *head_ref = sorted_merge(a, b);
}

// Helper to push a node to the front of the list
void push(struct Node** head_ref, int new_data) {
    struct Node* new_node = (struct Node*)malloc(sizeof(struct Node));
    new_node->data = new_data;
    new_node->next = (*head_ref);
    (*head_ref) = new_node;
}

// Helper to print linked list
void print_list(struct Node* node) {
    while (node != NULL) {
        printf("%d -> ", node->data);
        node = node->next;
    }
    printf("NULL\n");
}

// Helper to free memory
void free_list(struct Node* head) {
    struct Node* temp;
    while (head != NULL) {
        temp = head;
        head = head->next;
        free(temp);
    }
}

int main() {
    struct Node* head = NULL;
    push(&head, 10);
    push(&head, 82);
    push(&head, 9);
    push(&head, 3);
    push(&head, 43);
    push(&head, 27);
    push(&head, 38);

    printf("Original Linked List:\n");
    print_list(head);

    merge_sort_on_linked_list(&head);

    printf("Sorted Linked List:\n");
    print_list(head);

    free_list(head);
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

// Helper function to create a new tree node
struct TreeNode* create_tree_node(int data) {
    struct TreeNode* node = (struct TreeNode*)malloc(sizeof(struct TreeNode));
    node->data = data;
    node->left = NULL;
    node->right = NULL;
    return node;
}

// Count total nodes in tree
int count_nodes(struct TreeNode* root) {
    if (root == NULL) return 0;
    return 1 + count_nodes(root->left) + count_nodes(root->right);
}

// Store elements in an array via in-order traversal
void store_elements(struct TreeNode* root, int arr[], int* index) {
    if (root == NULL) return;
    store_elements(root->left, arr, index);
    arr[(*index)++] = root->data;
    store_elements(root->right, arr, index);
}

// Merge helper for array
void merge_tree_array(int arr[], int left, int mid, int right) {
    int n1 = mid - left + 1;
    int n2 = right - mid;
    int* L = (int*)malloc(n1 * sizeof(int));
    int* R = (int*)malloc(n2 * sizeof(int));

    for (int i = 0; i < n1; i++) L[i] = arr[left + i];
    for (int j = 0; j < n2; j++) R[j] = arr[mid + 1 + j];

    int i = 0, j = 0, k = left;
    while (i < n1 && j < n2) {
        if (L[i] <= R[j]) {
            arr[k++] = L[i++];
        } else {
            arr[k++] = R[j++];
        }
    }
    while (i < n1) arr[k++] = L[i++];
    while (j < n2) arr[k++] = R[j++];

    free(L);
    free(R);
}

// Merge sort on array
void merge_sort(int arr[], int left, int right) {
    if (left < right) {
        int mid = left + (right - left) / 2;
        merge_sort(arr, left, mid);
        merge_sort(arr, mid + 1, right);
        merge_tree_array(arr, left, mid, right);
    }
}

// Build a balanced BST from sorted array (Divide and Conquer)
struct TreeNode* sorted_array_to_bst(int arr[], int start, int end) {
    if (start > end) return NULL;
    int mid = start + (end - start) / 2;
    struct TreeNode* root = create_tree_node(arr[mid]);
    root->left = sorted_array_to_bst(arr, start, mid - 1);
    root->right = sorted_array_to_bst(arr, mid + 1, end);
    return root;
}

// In-order traversal print
void inorder_print(struct TreeNode* root) {
    if (root == NULL) return;
    inorder_print(root->left);
    printf("%d ", root->data);
    inorder_print(root->right);
}

// Merge sort on tree: extracts values, sorts using merge sort, and builds a balanced BST
struct TreeNode* merge_sort_on_tree(struct TreeNode* root) {
    int n = count_nodes(root);
    if (n <= 1) return root;

    int* arr = (int*)malloc(n * sizeof(int));
    int index = 0;
    store_elements(root, arr, &index);

    merge_sort(arr, 0, n - 1);

    struct TreeNode* new_root = sorted_array_to_bst(arr, 0, n - 1);
    free(arr);
    return new_root;
}

int main() {
    // Construct an unsorted binary tree
    //         30
    //        /  \
    //       50   10
    //      /  \
    //     40   20
    struct TreeNode* root = create_tree_node(30);
    root->left = create_tree_node(50);
    root->right = create_tree_node(10);
    root->left->left = create_tree_node(40);
    root->left->right = create_tree_node(20);

    printf("Original Tree (In-order): ");
    inorder_print(root);
    printf("\n");

    struct TreeNode* sorted_root = merge_sort_on_tree(root);

    printf("Sorted Tree (In-order):   ");
    inorder_print(sorted_root);
    printf("\n");

    return 0;
}
```

## Complexity
- **Time Complexity:**
  - **Best Case:** $O(N \log N)$
  - **Average Case:** $O(N \log N)$
  - **Worst Case:** $O(N \log N)$
- **Space Complexity:**
  - **Arrays:** $O(N)$ auxiliary space (for temporary merge buffers) + $O(\log N)$ call stack.
  - **Linked Lists:** $O(1)$ auxiliary data space (pointer manipulation) + $O(\log N)$ call stack.

## Positives and Negatives
### Positives:
- **Guaranteed $O(N \log N)$ Performance:** Consistent run time regardless of input ordering.
- **Stable Sort:** Preserves the relative order of records with equal keys.
- **Optimal for Linked Lists:** Can sort linked lists in $O(N \log N)$ time without random access.
- **Parallelizable & External Sorting Friendly:** Well suited for parallel processing and external sorting (e.g. tape drives, large disk files).

### Negatives:
- **$O(N)$ Space Overhead on Arrays:** Requires additional memory allocation to merge arrays.
- **Higher Constant Factors:** Extra data copying back and forth makes it slower in practice than Quick Sort for small/medium in-memory arrays.
- **Not In-Place for Arrays:** Standard array Merge Sort requires auxiliary memory buffers.
