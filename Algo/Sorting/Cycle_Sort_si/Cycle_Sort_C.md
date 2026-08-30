# Cycle Sort

## Definition
**What it does:** An in-place, unstable sorting algorithm based on permutation cycles that achieves the theoretical minimum number of memory writes to sort an array.

## Identification (Pehchan)
**When to use it / Signature Trait:** When write operations to memory are extremely costly, slow, or cause physical wear on the storage medium (such as Flash memory or EEPROM).

---

## Information
`Cycle Sort` is a comparison sorting algorithm based on the idea that the permutation to be sorted can be factored into disjoint cycles.
- It is theoretically optimal in terms of the total number of writes to the original array: each element is written either zero times (if already in its correct position) or once to its final position (after cyclic rotation).
- To sort an element, the algorithm computes its correct final index by counting how many elements in the array are strictly smaller than it, and then places it there by swapping with the displaced element, continuing this rotation until the cycle is closed.
- Below you'll find representations of how `Cycle Sort` is implemented for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

// Cycle Sort implementation for Array
// Returns the total number of memory writes performed
int cycle_sort(int arr[], int n) {
    int writes = 0;

    // Loop through the array to find cycles to rotate
    for (int cycle_start = 0; cycle_start <= n - 2; cycle_start++) {
        int item = arr[cycle_start];

        // Find where to put the item by counting all smaller elements to its right
        int pos = cycle_start;
        for (int i = cycle_start + 1; i < n; i++) {
            if (arr[i] < item) {
                pos++;
            }
        }

        // If the item is already in correct position
        if (pos == cycle_start) {
            continue;
        }

        // Skip duplicate elements
        while (item == arr[pos]) {
            pos++;
        }

        // Put the item to its correct position
        if (pos != cycle_start) {
            int temp = item;
            item = arr[pos];
            arr[pos] = temp;
            writes++;
        }

        // Rotate the rest of the cycle
        while (pos != cycle_start) {
            pos = cycle_start;

            // Find where to put the displaced item
            for (int i = cycle_start + 1; i < n; i++) {
                if (arr[i] < item) {
                    pos++;
                }
            }

            // Skip duplicate elements
            while (item == arr[pos]) {
                pos++;
            }

            // Put the item in its right position
            if (item != arr[pos]) {
                int temp = item;
                item = arr[pos];
                arr[pos] = temp;
                writes++;
            }
        }
    }
    return writes;
}

void cycle_sort_on_array(int arr[], int n) {
    int writes = cycle_sort(arr, n);
    printf("Cycle Sort executed on Array. Total memory writes: %d\n", writes);
}

void print_array(int arr[], int n) {
    for (int i = 0; i < n; i++) {
        printf("%d ", arr[i]);
    }
    printf("\n");
}

int main() {
    int arr[] = {4, 2, 9, 1, 5, 2, 8, 3, 7, 6};
    int n = sizeof(arr) / sizeof(arr[0]);

    printf("Original array: ");
    print_array(arr, n);

    cycle_sort_on_array(arr, n);

    printf("Sorted array:   ");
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

static int cycle_sort_helper(int arr[], int n) {
    int writes = 0;
    for (int cycle_start = 0; cycle_start <= n - 2; cycle_start++) {
        int item = arr[cycle_start];
        int pos = cycle_start;
        for (int i = cycle_start + 1; i < n; i++) {
            if (arr[i] < item) {
                pos++;
            }
        }

        if (pos == cycle_start) continue;

        while (item == arr[pos]) pos++;

        if (pos != cycle_start) {
            int temp = item;
            item = arr[pos];
            arr[pos] = temp;
            writes++;
        }

        while (pos != cycle_start) {
            pos = cycle_start;
            for (int i = cycle_start + 1; i < n; i++) {
                if (arr[i] < item) {
                    pos++;
                }
            }

            while (item == arr[pos]) pos++;

            if (item != arr[pos]) {
                int temp = item;
                item = arr[pos];
                arr[pos] = temp;
                writes++;
            }
        }
    }
    return writes;
}

void cycle_sort_on_linked_list(struct Node* head) {
    if (!head) return;

    // Count nodes in linked list
    int n = 0;
    struct Node* curr = head;
    while (curr) {
        n++;
        curr = curr->next;
    }

    // Transfer linked list data to array for cycle sort
    int* arr = (int*)malloc(n * sizeof(int));
    curr = head;
    for (int i = 0; i < n; i++) {
        arr[i] = curr->data;
        curr = curr->next;
    }

    // Sort the extracted array using Cycle Sort
    cycle_sort_helper(arr, n);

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

static int cycle_sort_tree_helper(int arr[], int n) {
    int writes = 0;
    for (int cycle_start = 0; cycle_start <= n - 2; cycle_start++) {
        int item = arr[cycle_start];
        int pos = cycle_start;
        for (int i = cycle_start + 1; i < n; i++) {
            if (arr[i] < item) {
                pos++;
            }
        }

        if (pos == cycle_start) continue;

        while (item == arr[pos]) pos++;

        if (pos != cycle_start) {
            int temp = item;
            item = arr[pos];
            arr[pos] = temp;
            writes++;
        }

        while (pos != cycle_start) {
            pos = cycle_start;
            for (int i = cycle_start + 1; i < n; i++) {
                if (arr[i] < item) {
                    pos++;
                }
            }

            while (item == arr[pos]) pos++;

            if (item != arr[pos]) {
                int temp = item;
                item = arr[pos];
                arr[pos] = temp;
                writes++;
            }
        }
    }
    return writes;
}

static void collect_tree_elements(struct TreeNode* root, int arr[], int* index) {
    if (!root) return;
    collect_tree_elements(root->left, arr, index);
    arr[(*index)++] = root->data;
    collect_tree_elements(root->right, arr, index);
}

static int count_tree_nodes(struct TreeNode* root) {
    if (!root) return 0;
    return 1 + count_tree_nodes(root->left) + count_tree_nodes(root->right);
}

void cycle_sort_on_tree(struct TreeNode* root) {
    if (!root) return;

    int n = count_tree_nodes(root);
    int* arr = (int*)malloc(n * sizeof(int));
    int index = 0;
    collect_tree_elements(root, arr, &index);

    // Sort tree elements using Cycle Sort
    cycle_sort_tree_helper(arr, n);

    printf("Sorted Tree Elements using Cycle Sort:\n");
    for (int i = 0; i < n; i++) {
        printf("%d ", arr[i]);
    }
    printf("\n");

    free(arr);
}
```

## Complexity
- **Time Complexity:**
  - Best Case: $O(N^2)$
  - Average Case: $O(N^2)$
  - Worst Case: $O(N^2)$
- **Space Complexity:** $O(1)$ auxiliary space (in-place)
- **Memory Writes:**
  - Optimal write complexity: performs at most $N - 1$ writes in best case and $O(N)$ writes in worst case (at most $N$ writes total for distinct elements).

## Positives and Negatives
### Positives:
- Theoretically optimal number of memory writes ($O(N)$ writes), minimizing wear on flash memory/EEPROM.
- In-place sorting requiring only $O(1)$ additional auxiliary memory.
- Does not modify elements that are already located at their correct positions.

### Negatives:
- Time complexity is $O(N^2)$ even in best-case scenarios due to exhaustive counting passes.
- Not a stable sort (equal elements can have their relative ordering swapped).
- Slower than $O(N \log N)$ sorting algorithms (Quick Sort, Merge Sort, Heap Sort) for general-purpose workloads.
