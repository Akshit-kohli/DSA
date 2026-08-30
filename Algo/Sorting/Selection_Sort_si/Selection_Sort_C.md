# Selection Sort

## Definition
**What it does:** Repeatedly finds the minimum element and places it at the beginning.

## Identification (Pehchan)
**When to use it / Signature Trait:** When memory writes are costly; makes at most O(N) swaps.

---

## Information
`Selection Sort` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Selection Sort` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

void swap(int *xp, int *yp) {
    int temp = *xp;
    *xp = *yp;
    *yp = temp;
}

void selection_sort_on_array(int arr[], int n) {
    int i, j, min_idx;
    
    // One by one move boundary of unsorted subarray
    for (i = 0; i < n - 1; i++) {
        // Find the minimum element in unsorted array
        min_idx = i;
        for (j = i + 1; j < n; j++) {
            if (arr[j] < arr[min_idx]) {
                min_idx = j;
            }
        }
        
        // Swap the found minimum element with the first element of unsorted part
        if (min_idx != i) {
            swap(&arr[min_idx], &arr[i]);
        }
    }
}

void print_array(int arr[], int size) {
    for (int i = 0; i < size; i++) {
        printf("%d ", arr[i]);
    }
    printf("\n");
}

int main() {
    int arr[] = {64, 25, 12, 22, 11};
    int n = sizeof(arr) / sizeof(arr[0]);
    
    printf("Original array:\n");
    print_array(arr, n);
    
    selection_sort_on_array(arr, n);
    
    printf("Sorted array:\n");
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

void selection_sort_on_linked_list(struct Node* head) {
    struct Node* temp = head;
    
    // Traverse the linked list
    while (temp != NULL) {
        struct Node* min_node = temp;
        struct Node* r = temp->next;
        
        // Find minimum element in the remaining unsorted linked list
        while (r != NULL) {
            if (r->data < min_node->data) {
                min_node = r;
            }
            r = r->next;
        }
        
        // Swap values between current node and minimum node
        if (min_node != temp) {
            int swap_val = temp->data;
            temp->data = min_node->data;
            min_node->data = swap_val;
        }
        
        temp = temp->next;
    }
}

void print_list(struct Node* node) {
    while (node != NULL) {
        printf("%d ", node->data);
        node = node->next;
    }
    printf("\n");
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

// Helper function to find the node with minimum value in a binary tree subtree
struct TreeNode* find_min_node(struct TreeNode* root) {
    if (root == NULL) return NULL;
    
    struct TreeNode* min_node = root;
    struct TreeNode* left_min = find_min_node(root->left);
    struct TreeNode* right_min = find_min_node(root->right);
    
    if (left_min != NULL && left_min->data < min_node->data) {
        min_node = left_min;
    }
    if (right_min != NULL && right_min->data < min_node->data) {
        min_node = right_min;
    }
    
    return min_node;
}

// Tree selection sort: repeatedly finds minimum in subtree and swaps with current node
void selection_sort_on_tree(struct TreeNode* root) {
    if (root == NULL) return;
    
    struct TreeNode* min_node = find_min_node(root);
    if (min_node != root) {
        int temp = root->data;
        root->data = min_node->data;
        min_node->data = temp;
    }
    
    selection_sort_on_tree(root->left);
    selection_sort_on_tree(root->right);
}
```

## Complexity
- **Time Complexity:**
  - **Best Case:** O(N^2) (Always compares all pairs)
  - **Average Case:** O(N^2)
  - **Worst Case:** O(N^2)
- **Space Complexity:** O(1) auxiliary space (In-place sorting algorithm)

## Positives and Negatives
### Positives:
- Simple to understand and implement.
- In-place sorting algorithm requiring only O(1) auxiliary space.
- Minimizes memory writes: makes at most O(N) swaps, which is optimal when write operations are expensive.

### Negatives:
- Time complexity is O(N^2) even if the input is already sorted.
- Inefficient on large datasets compared to O(N log N) algorithms.
- Default array implementation is not stable.
