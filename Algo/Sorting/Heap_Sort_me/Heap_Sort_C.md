# Heap Sort

## Definition
**What it does:** Builds a max-heap/min-heap from the input elements and extracts the top element repeatedly to sort the collection.

## Identification (Pehchan)
**When to use it / Signature Trait:** Guaranteed $O(N \log N)$ time complexity; in-place; when stability is not required.

---

## Information
`Heap Sort` is a comparison-based sorting algorithm based on the Binary Heap data structure.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Heap Sort` is implemented for Arrays, Linked Lists, and Trees in C.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

void swap(int* a, int* b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}

// To heapify a subtree rooted with node i which is an index in arr[].
// n is size of heap
void heapify(int arr[], int n, int i) {
    int largest = i;          // Initialize largest as root
    int left = 2 * i + 1;     // left child = 2*i + 1
    int right = 2 * i + 2;    // right child = 2*i + 2

    // If left child is larger than root
    if (left < n && arr[left] > arr[largest])
        largest = left;

    // If right child is larger than largest so far
    if (right < n && arr[right] > arr[largest])
        largest = right;

    // If largest is not root
    if (largest != i) {
        swap(&arr[i], &arr[largest]);
        // Recursively heapify the affected sub-tree
        heapify(arr, n, largest);
    }
}

// Main function to do heap sort
void heap_sort_on_array(int arr[], int n) {
    // Build heap (rearrange array)
    for (int i = n / 2 - 1; i >= 0; i--)
        heapify(arr, n, i);

    // One by one extract an element from heap
    for (int i = n - 1; i > 0; i--) {
        // Move current root to end
        swap(&arr[0], &arr[i]);

        // Call max heapify on the reduced heap
        heapify(arr, i, 0);
    }
}

void print_array(int arr[], int n) {
    for (int i = 0; i < n; i++)
        printf("%d ", arr[i]);
    printf("\n");
}

int main() {
    int arr[] = {12, 11, 13, 5, 6, 7};
    int n = sizeof(arr) / sizeof(arr[0]);

    printf("Original Array:\n");
    print_array(arr, n);

    heap_sort_on_array(arr, n);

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

static void swap_val(int* a, int* b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}

static void heapify_list(int arr[], int n, int i) {
    int largest = i;
    int left = 2 * i + 1;
    int right = 2 * i + 2;

    if (left < n && arr[left] > arr[largest])
        largest = left;

    if (right < n && arr[right] > arr[largest])
        largest = right;

    if (largest != i) {
        swap_val(&arr[i], &arr[largest]);
        heapify_list(arr, n, largest);
    }
}

void heap_sort_on_linked_list(struct Node* head) {
    if (!head) return;

    // Count nodes
    int n = 0;
    struct Node* curr = head;
    while (curr) {
        n++;
        curr = curr->next;
    }

    // Copy linked list data to array
    int* arr = (int*)malloc(n * sizeof(int));
    curr = head;
    for (int i = 0; i < n; i++) {
        arr[i] = curr->data;
        curr = curr->next;
    }

    // Build max heap
    for (int i = n / 2 - 1; i >= 0; i--)
        heapify_list(arr, n, i);

    // Extract elements from heap
    for (int i = n - 1; i > 0; i--) {
        swap_val(&arr[0], &arr[i]);
        heapify_list(arr, i, 0);
    }

    // Write back sorted values into linked list
    curr = head;
    for (int i = 0; i < n; i++) {
        curr->data = arr[i];
        curr = curr->next;
    }

    free(arr);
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

static void swap_tree(int* a, int* b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}

static void heapify_tree_arr(int arr[], int n, int i) {
    int largest = i;
    int left = 2 * i + 1;
    int right = 2 * i + 2;

    if (left < n && arr[left] > arr[largest])
        largest = left;

    if (right < n && arr[right] > arr[largest])
        largest = right;

    if (largest != i) {
        swap_tree(&arr[i], &arr[largest]);
        heapify_tree_arr(arr, n, largest);
    }
}

static void collect_tree_data(struct TreeNode* root, int arr[], int* index) {
    if (!root) return;
    arr[(*index)++] = root->data;
    collect_tree_data(root->left, arr, index);
    collect_tree_data(root->right, arr, index);
}

static int count_tree_nodes(struct TreeNode* root) {
    if (!root) return 0;
    return 1 + count_tree_nodes(root->left) + count_tree_nodes(root->right);
}

void heap_sort_on_tree(struct TreeNode* root) {
    if (!root) return;

    int n = count_tree_nodes(root);
    int* arr = (int*)malloc(n * sizeof(int));
    int index = 0;
    collect_tree_data(root, arr, &index);

    // Build max heap
    for (int i = n / 2 - 1; i >= 0; i--)
        heapify_tree_arr(arr, n, i);

    // Extract elements from heap
    for (int i = n - 1; i > 0; i--) {
        swap_tree(&arr[0], &arr[i]);
        heapify_tree_arr(arr, i, 0);
    }

    printf("Sorted Tree Elements:\n");
    for (int i = 0; i < n; i++) {
        printf("%d ", arr[i]);
    }
    printf("\n");

    free(arr);
}
```

## Complexity
- **Time Complexity:**
  - Best Case: $O(N \log N)$
  - Average Case: $O(N \log N)$
  - Worst Case: $O(N \log N)$
- **Space Complexity:** $O(1)$ auxiliary space for arrays (in-place).

## Positives and Negatives
### Positives:
- Guaranteed $O(N \log N)$ performance in all cases (best, average, worst).
- In-place algorithm requiring $O(1)$ auxiliary space on array structures.
- Does not suffer from quadratic worst-case degradation like Quick Sort.

### Negatives:
- Unstable sorting algorithm (does not preserve relative order of equal keys).
- Poor cache locality compared to Quick Sort due to jumping memory access patterns across tree levels.
- Higher constant factor overhead than Quick Sort in practice.
