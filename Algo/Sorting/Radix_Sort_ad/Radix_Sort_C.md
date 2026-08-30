# Radix Sort

## Definition
**What it does:** Sorts numbers digit by digit starting from the least significant digit (LSD) up to the most significant digit (MSD) using a stable subroutine like Counting Sort.

## Identification (Pehchan)
**When to use it / Signature Trait:** Sorting large lists of integers or fixed-length strings in linear $O(d \times N)$ time without comparison operations.

---

## Information
`Radix Sort` is a non-comparative sorting algorithm in computer science.
- It operates on individual digits (or bytes) of numbers to produce a sorted sequence in $O(d \cdot (N + k))$ time.
- Below you'll find representations of how `Radix Sort` is implemented for Arrays, Linked Lists, and Trees in standard C.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

// Utility function to get the maximum value in an array
int getMax(int arr[], int n) {
    int max = arr[0];
    for (int i = 1; i < n; i++) {
        if (arr[i] > max)
            max = arr[i];
    }
    return max;
}

// Stable counting sort subroutine based on digit represented by exp (10^i)
void countingSortByDigit(int arr[], int n, int exp) {
    int *output = (int *)malloc(sizeof(int) * n);
    if (!output) return;
    int count[10] = {0};

    // Store frequency of digits
    for (int i = 0; i < n; i++) {
        int digit = (arr[i] / exp) % 10;
        count[digit]++;
    }

    // Accumulate prefix sums so count[i] has the position of this digit in output
    for (int i = 1; i < 10; i++) {
        count[i] += count[i - 1];
    }

    // Build the output array from right to left to preserve stability
    for (int i = n - 1; i >= 0; i--) {
        int digit = (arr[i] / exp) % 10;
        output[count[digit] - 1] = arr[i];
        count[digit]--;
    }

    // Copy sorted output back to original array
    for (int i = 0; i < n; i++) {
        arr[i] = output[i];
    }

    free(output);
}

// LSD Radix Sort for Arrays
void radix_sort_on_array(int arr[], int n) {
    if (n <= 1) return;
    int max = getMax(arr, n);

    // Apply counting sort for each digit place (1s, 10s, 100s, ...)
    for (int exp = 1; max / exp > 0; exp *= 10) {
        countingSortByDigit(arr, n, exp);
    }
}

void printArray(int arr[], int n) {
    for (int i = 0; i < n; i++) {
        printf("%d ", arr[i]);
    }
    printf("\n");
}

int main(void) {
    int arr[] = {170, 45, 75, 90, 802, 24, 2, 66};
    int n = sizeof(arr) / sizeof(arr[0]);

    printf("Original Array:\n");
    printArray(arr, n);

    radix_sort_on_array(arr, n);

    printf("Sorted Array using Radix Sort:\n");
    printArray(arr, n);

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
struct Node* createNode(int val) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->data = val;
    newNode->next = NULL;
    return newNode;
}

// Find maximum value in the linked list
int getListMax(struct Node* head) {
    int max = head ? head->data : 0;
    struct Node* curr = head;
    while (curr != NULL) {
        if (curr->data > max)
            max = curr->data;
        curr = curr->next;
    }
    return max;
}

// Radix sort on singly linked list using 10 bucket queues (in-place pointer manipulation)
struct Node* radix_sort_on_linked_list(struct Node* head) {
    if (!head || !head->next) return head;

    int max = getListMax(head);

    for (int exp = 1; max / exp > 0; exp *= 10) {
        struct Node* bucketHead[10] = {NULL};
        struct Node* bucketTail[10] = {NULL};

        // Distribute nodes into 10 buckets based on current digit
        struct Node* curr = head;
        while (curr != NULL) {
            int digit = (curr->data / exp) % 10;
            struct Node* nextNode = curr->next;
            curr->next = NULL;

            if (bucketHead[digit] == NULL) {
                bucketHead[digit] = curr;
                bucketTail[digit] = curr;
            } else {
                bucketTail[digit]->next = curr;
                bucketTail[digit] = curr;
            }
            curr = nextNode;
        }

        // Reassemble all 10 buckets in order from 0 to 9
        head = NULL;
        struct Node* tail = NULL;
        for (int i = 0; i < 10; i++) {
            if (bucketHead[i] != NULL) {
                if (head == NULL) {
                    head = bucketHead[i];
                    tail = bucketTail[i];
                } else {
                    tail->next = bucketHead[i];
                    tail = bucketTail[i];
                }
            }
        }
    }
    return head;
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

// Count total nodes in binary tree
int countTreeNodes(struct TreeNode* root) {
    if (!root) return 0;
    return 1 + countTreeNodes(root->left) + countTreeNodes(root->right);
}

// In-order traversal to extract tree data into an array
void treeToArray(struct TreeNode* root, int arr[], int* index) {
    if (!root) return;
    treeToArray(root->left, arr, index);
    arr[(*index)++] = root->data;
    treeToArray(root->right, arr, index);
}

// In-order traversal to write sorted values back into tree nodes
void arrayToTree(struct TreeNode* root, int arr[], int* index) {
    if (!root) return;
    arrayToTree(root->left, arr, index);
    root->data = arr[(*index)++];
    arrayToTree(root->right, arr, index);
}

// Sort binary tree node values using Radix Sort
void radix_sort_on_tree(struct TreeNode* root) {
    if (!root) return;
    int n = countTreeNodes(root);
    int* arr = (int*)malloc(sizeof(int) * n);
    if (!arr) return;

    int idx = 0;
    treeToArray(root, arr, &idx);

    radix_sort_on_array(arr, n);

    idx = 0;
    arrayToTree(root, arr, &idx);

    free(arr);
}
```

## Complexity
- **Time Complexity:** $O(d \times (N + k))$ where $N$ is the number of elements, $d$ is the number of digits in the maximum number ($\approx \log_k(\max)$), and $k$ is the radix / base (10 for decimal representation). Best, Average, and Worst cases are all $O(d \times (N + k))$.
- **Space Complexity:** $O(N + k)$ auxiliary space for arrays (counting array and output buffer); $O(k)$ auxiliary space for linked lists.

## Positives and Negatives
### Positives:
- Linear time complexity $O(d \times N)$ when the number of digits $d$ is constant or small, outperforming $O(N \log N)$ comparison sorts.
- Stable sorting algorithm: preserves the relative ordering of identical keys.
- Operates very efficiently on integers, fixed-length strings, and binary keys.

### Negatives:
- Requires extra auxiliary memory ($O(N + k)$) for array sorting.
- High constant factor overhead compared to in-place cache-friendly comparison sorts (like QuickSort).
- Not naturally suited for variable-length floating point numbers without specialized encoding.
