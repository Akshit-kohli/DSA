# Shell Sort

## Definition
**What it does:** An optimization of insertion sort that compares and swaps elements far apart using diminishing gap intervals.

## Identification (Pehchan)
**When to use it / Signature Trait:** Medium-sized arrays; embedded systems with tight memory; situations where recursion stack overhead is undesirable.

---

## Information
`Shell Sort` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Shell Sort` is implemented and adapted for Arrays, Linked Lists, and Trees in standard C.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

// Shell Sort implementation for Arrays
void shell_sort_on_array(int arr[], int n) {
    // Start with a large gap, then reduce the gap
    for (int gap = n / 2; gap > 0; gap /= 2) {
        // Perform a gapped insertion sort for this gap size
        for (int i = gap; i < n; i++) {
            int temp = arr[i];
            int j;
            // Shift earlier gap-sorted elements up until the correct location for arr[i] is found
            for (j = i; j >= gap && arr[j - gap] > temp; j -= gap) {
                arr[j] = arr[j - gap];
            }
            // Put temp (original arr[i]) in its correct location
            arr[j] = temp;
        }
    }
}

// Utility function to print an array
void print_array(int arr[], int n) {
    for (int i = 0; i < n; i++) {
        printf("%d ", arr[i]);
    }
    printf("\n");
}

int main() {
    int arr[] = {64, 34, 25, 12, 22, 11, 90, 5};
    int n = sizeof(arr) / sizeof(arr[0]);

    printf("Original Array:\n");
    print_array(arr, n);

    shell_sort_on_array(arr, n);

    printf("Sorted Array (Shell Sort):\n");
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

// Utility function to create a new linked list node
struct Node* create_node(int data) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->data = data;
    newNode->next = NULL;
    return newNode;
}

// Function to count nodes in the linked list
int count_nodes(struct Node* head) {
    int count = 0;
    while (head != NULL) {
        count++;
        head = head->next;
    }
    return count;
}

// Shell Sort adapted for Linked List via node pointer indexing
struct Node* shell_sort_on_linked_list(struct Node* head) {
    int n = count_nodes(head);
    if (n <= 1) return head;

    // Collect node pointers in an indexed array for O(1) gapped access
    struct Node** node_arr = (struct Node**)malloc(n * sizeof(struct Node*));
    struct Node* curr = head;
    for (int i = 0; i < n; i++) {
        node_arr[i] = curr;
        curr = curr->next;
    }

    // Apply Shell Sort on the array of node pointers
    for (int gap = n / 2; gap > 0; gap /= 2) {
        for (int i = gap; i < n; i++) {
            struct Node* temp = node_arr[i];
            int j;
            for (j = i; j >= gap && node_arr[j - gap]->data > temp->data; j -= gap) {
                node_arr[j] = node_arr[j - gap];
            }
            node_arr[j] = temp;
        }
    }

    // Re-link the linked list nodes in sorted sequence
    for (int i = 0; i < n - 1; i++) {
        node_arr[i]->next = node_arr[i + 1];
    }
    node_arr[n - 1]->next = NULL;

    struct Node* new_head = node_arr[0];
    free(node_arr);
    return new_head;
}

// Utility function to print linked list
void print_list(struct Node* head) {
    while (head != NULL) {
        printf("%d -> ", head->data);
        head = head->next;
    }
    printf("NULL\n");
}

// Utility function to free linked list
void free_list(struct Node* head) {
    while (head != NULL) {
        struct Node* temp = head;
        head = head->next;
        free(temp);
    }
}

int main() {
    struct Node* head = create_node(45);
    head->next = create_node(12);
    head->next->next = create_node(89);
    head->next->next->next = create_node(34);
    head->next->next->next->next = create_node(7);
    head->next->next->next->next->next = create_node(23);

    printf("Original Linked List:\n");
    print_list(head);

    head = shell_sort_on_linked_list(head);

    printf("Sorted Linked List (Shell Sort):\n");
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

// Utility function to create a new tree node
struct TreeNode* create_tree_node(int data) {
    struct TreeNode* newNode = (struct TreeNode*)malloc(sizeof(struct TreeNode));
    newNode->data = data;
    newNode->left = NULL;
    newNode->right = NULL;
    return newNode;
}

// Shell Sort helper for array
void shell_sort_array_helper(int arr[], int n) {
    for (int gap = n / 2; gap > 0; gap /= 2) {
        for (int i = gap; i < n; i++) {
            int temp = arr[i];
            int j;
            for (j = i; j >= gap && arr[j - gap] > temp; j -= gap) {
                arr[j] = arr[j - gap];
            }
            arr[j] = temp;
        }
    }
}

// Traverse tree to collect node values
void collect_tree_elements(struct TreeNode* root, int arr[], int* index) {
    if (root == NULL) return;
    arr[(*index)++] = root->data;
    collect_tree_elements(root->left, arr, index);
    collect_tree_elements(root->right, arr, index);
}

// Count total nodes in tree
int count_tree_nodes(struct TreeNode* root) {
    if (root == NULL) return 0;
    return 1 + count_tree_nodes(root->left) + count_tree_nodes(root->right);
}

// Build a balanced Binary Search Tree from a sorted array
struct TreeNode* sorted_array_to_bst(int arr[], int start, int end) {
    if (start > end) return NULL;
    int mid = start + (end - start) / 2;
    struct TreeNode* root = create_tree_node(arr[mid]);
    root->left = sorted_array_to_bst(arr, start, mid - 1);
    root->right = sorted_array_to_bst(arr, mid + 1, end);
    return root;
}

// Inorder traversal to display elements in sorted order
void inorder_print(struct TreeNode* root) {
    if (root == NULL) return;
    inorder_print(root->left);
    printf("%d ", root->data);
    inorder_print(root->right);
}

// Utility function to free tree memory
void free_tree(struct TreeNode* root) {
    if (root == NULL) return;
    free_tree(root->left);
    free_tree(root->right);
    free(root);
}

// Shell Sort adapted for Tree: extracts elements, sorts with Shell Sort, and reconstructs a balanced BST
struct TreeNode* shell_sort_on_tree(struct TreeNode* root) {
    int n = count_tree_nodes(root);
    if (n <= 1) return root;

    int* arr = (int*)malloc(n * sizeof(int));
    int index = 0;
    collect_tree_elements(root, arr, &index);

    // Apply Shell Sort on extracted elements
    shell_sort_array_helper(arr, n);

    // Free original tree structure
    free_tree(root);

    // Reconstruct balanced BST
    struct TreeNode* sorted_tree = sorted_array_to_bst(arr, 0, n - 1);
    free(arr);
    return sorted_tree;
}

int main() {
    struct TreeNode* root = create_tree_node(50);
    root->left = create_tree_node(30);
    root->right = create_tree_node(70);
    root->left->left = create_tree_node(20);
    root->left->right = create_tree_node(40);
    root->right->left = create_tree_node(60);
    root->right->right = create_tree_node(10);

    printf("Original Tree Inorder:\n");
    inorder_print(root);
    printf("\n");

    root = shell_sort_on_tree(root);

    printf("Tree after Shell Sort & Rebalancing (Inorder Traversal):\n");
    inorder_print(root);
    printf("\n");

    free_tree(root);
    return 0;
}
```

## Complexity
- **Time Complexity:**
  - **Best Case:** $O(N \log N)$ (or $O(N)$ for nearly sorted inputs depending on gap sequence)
  - **Average Case:** $O(N^{4/3})$ to $O(N^{3/2})$ (typically around $O(N^{1.25}) - O(N^{1.5})$ depending on gap sequence)
  - **Worst Case:** $O(N^2)$ (with Shell's original $N/2^k$ sequence) / $O(N^{3/2})$ (with Hibbard's sequence)
- **Space Complexity:** $O(1)$ auxiliary space for in-place array sorting ($O(N)$ for node pointer / restructuring adapters).

## Positives and Negatives
### Positives:
- In-place algorithm requiring $O(1)$ auxiliary memory for arrays.
- Substantially faster than $O(N^2)$ algorithms (Insertion Sort, Bubble Sort) on medium-sized datasets.
- Adaptive: exhibits high efficiency on partially or nearly sorted datasets.
- Simple iterative implementation without recursion overhead.

### Negatives:
- Unstable sorting algorithm: does not preserve the relative order of duplicate elements.
- Performance is strongly dependent on the choice of gap sequence.
- Slower than optimal $O(N \log N)$ algorithms (Quick Sort, Merge Sort, Heap Sort) on very large datasets.
