# Counting Sort

## Definition
**What it does:** Non-comparison integer sorting algorithm that counts occurrences of each distinct element within a specific range to place each element directly in its sorted position.

## Identification (Pehchan)
**When to use it / Signature Trait:** Keys are integers with a known range $K = \max - \min + 1$ that is $O(N)$. Achieves linear $O(N + K)$ time.

---

## Information
`Counting Sort` is a classic non-comparison-based sorting algorithm in computer science.
- It operates by determining, for each input element $x$, the number of elements less than or equal to $x$ via a frequency array and prefix sums.
- Stable sorting is preserved by iterating backward through the input array when placing elements into the output array.
- Below you'll find standard C implementations of `Counting Sort` adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

// Stable Counting Sort on Array (supports negative and positive integers)
void counting_sort_on_array(int arr[], int n) {
    if (n <= 1) return;

    // Step 1: Find the minimum and maximum elements to determine the range
    int min = arr[0], max = arr[0];
    for (int i = 1; i < n; i++) {
        if (arr[i] < min) min = arr[i];
        if (arr[i] > max) max = arr[i];
    }

    int range = max - min + 1;

    // Step 2: Allocate count array and output array
    int* count = (int*)calloc(range, sizeof(int));
    int* output = (int*)malloc(n * sizeof(int));
    if (!count || !output) {
        free(count);
        free(output);
        return;
    }

    // Step 3: Count frequencies of each element (with offset 'min')
    for (int i = 0; i < n; i++) {
        count[arr[i] - min]++;
    }

    // Step 4: Compute cumulative prefix sums
    for (int i = 1; i < range; i++) {
        count[i] += count[i - 1];
    }

    // Step 5: Build output array iterating backward to preserve stability
    for (int i = n - 1; i >= 0; i--) {
        output[count[arr[i] - min] - 1] = arr[i];
        count[arr[i] - min]--;
    }

    // Step 6: Copy sorted elements back to original array
    for (int i = 0; i < n; i++) {
        arr[i] = output[i];
    }

    free(count);
    free(output);
}

int main() {
    int arr[] = {4, -2, 2, 8, 3, 3, 1};
    int n = sizeof(arr) / sizeof(arr[0]);

    printf("Original Array:\n");
    for (int i = 0; i < n; i++) printf("%d ", arr[i]);
    printf("\n");

    counting_sort_on_array(arr, n);

    printf("Sorted Array:\n");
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

struct Node* createNode(int data) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    if (!newNode) return NULL;
    newNode->data = data;
    newNode->next = NULL;
    return newNode;
}

// Counting Sort adapted for Singly Linked List
void counting_sort_on_linked_list(struct Node* head) {
    if (!head || !head->next) return;

    // Step 1: Find min and max in linked list
    int min = head->data, max = head->data;
    struct Node* curr = head->next;
    while (curr != NULL) {
        if (curr->data < min) min = curr->data;
        if (curr->data > max) max = curr->data;
        curr = curr->next;
    }

    int range = max - min + 1;
    int* count = (int*)calloc(range, sizeof(int));
    if (!count) return;

    // Step 2: Populate frequency array
    curr = head;
    while (curr != NULL) {
        count[curr->data - min]++;
        curr = curr->next;
    }

    // Step 3: Overwrite node values in sorted order using frequencies
    curr = head;
    for (int i = 0; i < range; i++) {
        while (count[i] > 0) {
            curr->data = i + min;
            curr = curr->next;
            count[i]--;
        }
    }

    free(count);
}

void printList(struct Node* head) {
    struct Node* curr = head;
    while (curr != NULL) {
        printf("%d -> ", curr->data);
        curr = curr->next;
    }
    printf("NULL\n");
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

struct TreeNode* createTreeNode(int data) {
    struct TreeNode* node = (struct TreeNode*)malloc(sizeof(struct TreeNode));
    if (!node) return NULL;
    node->data = data;
    node->left = NULL;
    node->right = NULL;
    return node;
}

// Helper to determine min and max range across tree nodes
void get_tree_range(struct TreeNode* root, int* min, int* max) {
    if (!root) return;
    if (root->data < *min) *min = root->data;
    if (root->data > *max) *max = root->data;
    get_tree_range(root->left, min, max);
    get_tree_range(root->right, min, max);
}

// Helper to populate frequency count of tree values
void populate_tree_frequencies(struct TreeNode* root, int* count_arr, int min) {
    if (!root) return;
    count_arr[root->data - min]++;
    populate_tree_frequencies(root->left, count_arr, min);
    populate_tree_frequencies(root->right, count_arr, min);
}

// Helper to write sorted values back in-order (turning the tree into a BST)
void inorder_write_sorted(struct TreeNode* root, int* count_arr, int min, int range, int* current_idx) {
    if (!root) return;
    inorder_write_sorted(root->left, count_arr, min, range, current_idx);

    while (*current_idx < range && count_arr[*current_idx] == 0) {
        (*current_idx)++;
    }
    if (*current_idx < range) {
        root->data = *current_idx + min;
        count_arr[*current_idx]--;
    }

    inorder_write_sorted(root->right, count_arr, min, range, current_idx);
}

// Counting sort on Tree: sorts tree node values to satisfy BST in-order property
void counting_sort_on_tree(struct TreeNode* root) {
    if (!root) return;

    int min = root->data, max = root->data;
    get_tree_range(root, &min, &max);

    int range = max - min + 1;
    int* count_arr = (int*)calloc(range, sizeof(int));
    if (!count_arr) return;

    populate_tree_frequencies(root, count_arr, min);

    int current_idx = 0;
    inorder_write_sorted(root, count_arr, min, range, &current_idx);

    free(count_arr);
}

void printTreeInorder(struct TreeNode* root) {
    if (!root) return;
    printTreeInorder(root->left);
    printf("%d ", root->data);
    printTreeInorder(root->right);
}
```

## Complexity
- **Time Complexity:**
  - **Array:** $O(N + K)$ where $N$ is the number of elements and $K = \max - \min + 1$ is the range.
  - **Linked List:** $O(N + K)$ to traverse and overwrite elements.
  - **Tree:** $O(N + K)$ to traverse tree, count frequencies, and write sorted values in-order.
- **Space Complexity:** $O(N + K)$ auxiliary space for the frequency and output buffers.

## Positives and Negatives
### Positives:
- **Linear Time Complexity:** Runs in $O(N + K)$ time, making it faster than comparison-based sorts ($O(N \log N)$) when $K = O(N)$.
- **Stable Sort:** Preserves the relative order of duplicate elements when built with prefix sums and reverse traversal.
- **Non-Comparison Based:** Avoids element comparisons completely.

### Negatives:
- **Space Overhead:** Can require substantial auxiliary memory when the range $K$ is much larger than $N$.
- **Key Restrictions:** Restricted to discrete integer keys (or values easily mapped to integer indices).
