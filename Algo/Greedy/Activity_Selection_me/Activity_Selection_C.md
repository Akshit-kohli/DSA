# Activity Selection

## Definition
**What it does:** Selects the maximum number of non-overlapping activities.

## Identification (Pehchan)
**When to use it / Signature Trait:** Greedy scheduling; maximizing tasks completed.

---

## Information
`Activity Selection` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Activity Selection` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

struct Activity {
    int start, end;
};

int compare_activities(const void* a, const void* b) {
    return ((struct Activity*)a)->end - ((struct Activity*)b)->end;
}

void activity_selection_on_array(struct Activity arr[], int n) {
    qsort(arr, n, sizeof(struct Activity), compare_activities);
    
    printf("Selected Activities on Array:\n");
    int i = 0;
    printf("(%d, %d)\n", arr[i].start, arr[i].end);
    
    for (int j = 1; j < n; j++) {
        if (arr[j].start >= arr[i].end) {
            printf("(%d, %d)\n", arr[j].start, arr[j].end);
            i = j;
        }
    }
}

int main() {
    struct Activity arr[] = {{5, 9}, {1, 2}, {3, 4}, {0, 6}, {5, 7}, {8, 9}};
    int n = sizeof(arr)/sizeof(arr[0]);
    activity_selection_on_array(arr, n);
    return 0;
}
```

### Linked List Implementation
```c
#include <stdio.h>
#include <stdlib.h>

struct Node {
    int start;
    int end;
    struct Node* next;
};

// Assuming the list is already sorted by end times or we can insert in sorted order
void activity_selection_on_linked_list(struct Node* head) {
    if (!head) return;
    
    printf("Selected Activities on Linked List:\n");
    struct Node* current = head;
    printf("(%d, %d)\n", current->start, current->end);
    
    int last_end = current->end;
    current = current->next;
    
    while (current != NULL) {
        if (current->start >= last_end) {
            printf("(%d, %d)\n", current->start, current->end);
            last_end = current->end;
        }
        current = current->next;
    }
}
```

### Tree Implementation
```c
#include <stdio.h>
#include <stdlib.h>

struct TreeNode {
    int start;
    int end;
    struct TreeNode *left, *right;
};

// In-order traversal of a BST sorted by end time
void inorder_activity_selection(struct TreeNode* root, int* last_end) {
    if (root == NULL) return;
    
    inorder_activity_selection(root->left, last_end);
    
    if (root->start >= *last_end) {
        printf("(%d, %d)\n", root->start, root->end);
        *last_end = root->end;
    }
    
    inorder_activity_selection(root->right, last_end);
}

void activity_selection_on_tree(struct TreeNode* root) {
    printf("Selected Activities on Tree:\n");
    int last_end = -1;
    inorder_activity_selection(root, &last_end);
}
```

## Complexity
- **Time Complexity:** Varies based on the exact structure, typically between O(1) to O(N^2) or O(V+E) for graphs.
- **Space Complexity:** Typically O(1) auxiliary space, or O(N) for recursive call stacks / auxiliary structures.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.
- Can be highly efficient when paired with the right data structure.

### Negatives:
- Can suffer from performance degradation if used on an incompatible data structure.
- Some advanced algorithms have a steep learning curve or high space overhead.
```
