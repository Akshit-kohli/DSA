# Bubble Sort

## Definition
**What it does:** Repeatedly steps through the list, compares adjacent elements, and swaps them if they are in the wrong order until the collection is sorted.

## Identification (Pehchan)
**When to use it / Signature Trait:** Teaching purposes; detecting if an array or list is already sorted (runs in $O(N)$ with an early termination / swapped flag); when a simple, stable in-place sorting algorithm is sufficient for small datasets.

---

## Information
`Bubble Sort` is a classic comparison-based sorting algorithm in computer science.
- It operates by passing through the data structure multiple times, allowing the largest (or smallest) unsorted elements to "bubble up" to their correct positions at the end of each pass.
- Below you'll find representations of how `Bubble Sort` is implemented for Arrays, Linked Lists, and Trees in standard C.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdbool.h>

void swap(int *a, int *b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}

// Optimized Bubble Sort on Array with early termination
void bubble_sort_on_array(int arr[], int n) {
    for (int i = 0; i < n - 1; i++) {
        bool swapped = false;
        for (int j = 0; j < n - i - 1; j++) {
            if (arr[j] > arr[j + 1]) {
                swap(&arr[j], &arr[j + 1]);
                swapped = true;
            }
        }
        // If no two elements were swapped, array is already sorted
        if (!swapped) {
            break;
        }
    }
}

void print_array(int arr[], int n) {
    for (int i = 0; i < n; i++) {
        printf("%d ", arr[i]);
    }
    printf("\n");
}

int main(void) {
    int arr[] = {64, 34, 25, 12, 22, 11, 90};
    int n = sizeof(arr) / sizeof(arr[0]);

    printf("Original Array: ");
    print_array(arr, n);

    bubble_sort_on_array(arr, n);

    printf("Sorted Array:   ");
    print_array(arr, n);

    return 0;
}
```

### Linked List Implementation
```c
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

struct Node {
    int data;
    struct Node* next;
};

struct Node* create_node(int data) {
    struct Node* new_node = (struct Node*)malloc(sizeof(struct Node));
    new_node->data = data;
    new_node->next = NULL;
    return new_node;
}

// Bubble sort on singly linked list with early exit optimization
void bubble_sort_on_linked_list(struct Node* head) {
    if (head == NULL) return;

    bool swapped;
    struct Node* ptr1;
    struct Node* lptr = NULL; // Trailing pointer marking sorted portion

    do {
        swapped = false;
        ptr1 = head;

        while (ptr1->next != lptr) {
            if (ptr1->data > ptr1->next->data) {
                int temp = ptr1->data;
                ptr1->data = ptr1->next->data;
                ptr1->next->data = temp;
                swapped = true;
            }
            ptr1 = ptr1->next;
        }
        lptr = ptr1;
    } while (swapped);
}

void print_list(struct Node* head) {
    struct Node* temp = head;
    while (temp != NULL) {
        printf("%d", temp->data);
        if (temp->next != NULL) printf(" -> ");
        temp = temp->next;
    }
    printf("\n");
}

void free_list(struct Node* head) {
    while (head != NULL) {
        struct Node* temp = head;
        head = head->next;
        free(temp);
    }
}

int main(void) {
    struct Node* head = create_node(64);
    head->next = create_node(34);
    head->next->next = create_node(25);
    head->next->next->next = create_node(12);
    head->next->next->next->next = create_node(22);
    head->next->next->next->next->next = create_node(11);
    head->next->next->next->next->next->next = create_node(90);

    printf("Original Linked List: ");
    print_list(head);

    bubble_sort_on_linked_list(head);

    printf("Sorted Linked List:   ");
    print_list(head);

    free_list(head);
    return 0;
}
```

### Tree Implementation
```c
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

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

int count_nodes(struct TreeNode* root) {
    if (root == NULL) return 0;
    return 1 + count_nodes(root->left) + count_nodes(root->right);
}

// In-order traversal to extract values
void store_inorder(struct TreeNode* root, int* arr, int* index) {
    if (root == NULL) return;
    store_inorder(root->left, arr, index);
    arr[(*index)++] = root->data;
    store_inorder(root->right, arr, index);
}

// In-order traversal to write back sorted values
void array_to_tree_inorder(struct TreeNode* root, int* arr, int* index) {
    if (root == NULL) return;
    array_to_tree_inorder(root->left, arr, index);
    root->data = arr[(*index)++];
    array_to_tree_inorder(root->right, arr, index);
}

void bubble_sort(int arr[], int n) {
    for (int i = 0; i < n - 1; i++) {
        bool swapped = false;
        for (int j = 0; j < n - i - 1; j++) {
            if (arr[j] > arr[j + 1]) {
                int temp = arr[j];
                arr[j] = arr[j + 1];
                arr[j + 1] = temp;
                swapped = true;
            }
        }
        if (!swapped) break;
    }
}

// Bubble Sort on Tree: extracts tree values in-order, bubble sorts them, and restores them in-order
void bubble_sort_on_tree(struct TreeNode* root) {
    if (root == NULL) return;
    int n = count_nodes(root);
    int* arr = (int*)malloc(n * sizeof(int));
    int index = 0;

    store_inorder(root, arr, &index);
    bubble_sort(arr, n);

    index = 0;
    array_to_tree_inorder(root, arr, &index);

    free(arr);
}

void print_tree_inorder(struct TreeNode* root) {
    if (root == NULL) return;
    print_tree_inorder(root->left);
    printf("%d ", root->data);
    print_tree_inorder(root->right);
}

void free_tree(struct TreeNode* root) {
    if (root == NULL) return;
    free_tree(root->left);
    free_tree(root->right);
    free(root);
}

int main(void) {
    // Unsorted Binary Tree:
    //        30
    //       /  \
    //     50    10
    //    /  \
    //   40   20
    struct TreeNode* root = create_tree_node(30);
    root->left = create_tree_node(50);
    root->right = create_tree_node(10);
    root->left->left = create_tree_node(40);
    root->left->right = create_tree_node(20);

    printf("Original Tree (In-order): ");
    print_tree_inorder(root);
    printf("\n");

    bubble_sort_on_tree(root);

    printf("Sorted Tree (In-order):   ");
    print_tree_inorder(root);
    printf("\n");

    free_tree(root);
    return 0;
}
```

## Complexity
- **Time Complexity:**
  - **Best Case:** $O(N)$ when data is already sorted (due to the swapped flag early termination).
  - **Average Case:** $O(N^2)$ comparisons and swaps.
  - **Worst Case:** $O(N^2)$ when elements are sorted in reverse order.
  - **Tree Adapter:** $O(N + N^2) = O(N^2)$ due to extraction ($O(N)$), bubble sorting ($O(N^2)$), and restoration ($O(N)$).
- **Space Complexity:**
  - **Array Implementation:** $O(1)$ auxiliary space (in-place).
  - **Linked List Implementation:** $O(1)$ auxiliary space (in-place data swaps).
  - **Tree Implementation:** $O(N)$ auxiliary space (for dynamic array buffer and recursive call stack).

## Positives and Negatives
### Positives:
- **Simplicity:** Intuitive and easy to implement.
- **Adaptive:** Detects already sorted inputs in $O(N)$ time with early exit flag.
- **In-place & Stable:** Operates with $O(1)$ extra space and maintains relative order of duplicate elements.

### Negatives:
- **Inefficient on Large Data:** Quadratic $O(N^2)$ average/worst-case runtime makes it unsuitable for large datasets compared to $O(N \log N)$ sorting algorithms.
- **Excessive Swaps:** Can perform up to $O(N^2)$ write operations.
