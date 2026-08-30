# Longest Increasing Subsequence

## Definition
**What it does:** Finds the length of the longest subsequence that is strictly increasing.

## Identification (Pehchan)
**When to use it / Signature Trait:** O(N log N) with binary search; identifying trends/patterns.

---

## Information
`Longest Increasing Subsequence` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Longest Increasing Subsequence` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

void longest_increasing_subsequence_on_array(int arr[], int n) {
    // Implement Longest Increasing Subsequence logic for Array
    printf("Executing Longest Increasing Subsequence on Array...\n");
}

int main() {
    int arr[] = {10, 20, 30, 40, 50};
    int n = sizeof(arr)/sizeof(arr[0]);
    longest_increasing_subsequence_on_array(arr, n);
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

void longest_increasing_subsequence_on_linked_list(struct Node* head) {
    // Implement Longest Increasing Subsequence logic for Linked List
    printf("Executing Longest Increasing Subsequence on Linked List...\n");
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

void longest_increasing_subsequence_on_tree(struct TreeNode* root) {
    // Implement Longest Increasing Subsequence logic for Tree
    printf("Executing Longest Increasing Subsequence on Tree...\n");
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
