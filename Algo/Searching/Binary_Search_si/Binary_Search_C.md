# Binary Search

## Definition
**What it does:** Searches for a target element using the Binary Search strategy.

## Identification (Pehchan)
**When to use it / Signature Trait:** Dependent on the algorithm properties (e.g. sorted arrays).

---

## Information
`Binary Search` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Binary Search` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

int binary_search_on_array(int arr[], int n, int target) {
    int left = 0, right = n - 1;
    while (left <= right) {
        int mid = left + (right - left) / 2;
        if (arr[mid] == target) return mid;
        if (arr[mid] < target) left = mid + 1;
        else right = mid - 1;
    }
    return -1;
}

int main() {
    int arr[] = {10, 20, 30, 40, 50};
    int n = sizeof(arr)/sizeof(arr[0]);
    int target = 30;
    int result = binary_search_on_array(arr, n, target);
    printf("Result of Binary Search on Array: %d\n", result);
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

// Binary search on linked list is inefficient, but here is a basic implementation
struct Node* middle(struct Node* start, struct Node* last) {
    if (start == NULL) return NULL;
    struct Node* slow = start;
    struct Node* fast = start->next;
    while (fast != last) {
        fast = fast->next;
        if (fast != last) {
            slow = slow->next;
            fast = fast->next;
        }
    }
    return slow;
}
struct Node* binary_search_on_linked_list(struct Node* head, int target) {
    struct Node* start = head;
    struct Node* last = NULL;
    do {
        struct Node* mid = middle(start, last);
        if (mid == NULL) return NULL;
        if (mid->data == target) return mid;
        else if (mid->data < target) start = mid->next;
        else last = mid;
    } while (last == NULL || last != start);
    return NULL;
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

struct TreeNode* binary_search_on_tree(struct TreeNode* root, int target) {
    while (root != NULL) {
        if (root->data == target) return root;
        else if (root->data < target) root = root->right;
        else root = root->left;
    }
    return NULL;
}
```

## Complexity
- **Time Complexity:** Varies based on the algorithm and data structure.
- **Space Complexity:** Typically O(1) auxiliary space, or O(N) for recursive call stacks.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.

### Negatives:
- Can suffer from performance degradation if used on an incompatible data structure.
