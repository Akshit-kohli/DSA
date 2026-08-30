# Euclidean Algorithm

## Definition
**What it does:** Computes the Greatest Common Divisor (GCD) of two numbers.

## Identification (Pehchan)
**When to use it / Signature Trait:** Finding GCD or LCM of numbers; fraction simplification.

---

## Information
`Euclidean Algorithm` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Euclidean Algorithm` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

int gcd(int a, int b) {
    while (b != 0) {
        int temp = b;
        b = a % b;
        a = temp;
    }
    return a;
}

void euclidean_algorithm_on_array(int arr[], int n) {
    if (n == 0) return;
    int current_gcd = arr[0];
    for (int i = 1; i < n; i++) {
        current_gcd = gcd(current_gcd, arr[i]);
    }
    printf("GCD of Array: %d\n", current_gcd);
}

int main() {
    int arr[] = {24, 36, 48, 60};
    int n = sizeof(arr)/sizeof(arr[0]);
    euclidean_algorithm_on_array(arr, n);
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

int gcd_list(int a, int b) {
    return b == 0 ? a : gcd_list(b, a % b);
}

void euclidean_algorithm_on_linked_list(struct Node* head) {
    if (head == NULL) return;
    int current_gcd = head->data;
    struct Node* current = head->next;
    while (current != NULL) {
        current_gcd = gcd_list(current_gcd, current->data);
        current = current->next;
    }
    printf("GCD of Linked List: %d\n", current_gcd);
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

int gcd_tree(int a, int b) {
    return b == 0 ? a : gcd_tree(b, a % b);
}

void compute_gcd_tree(struct TreeNode* root, int* current_gcd) {
    if (root == NULL) return;
    *current_gcd = gcd_tree(*current_gcd, root->data);
    compute_gcd_tree(root->left, current_gcd);
    compute_gcd_tree(root->right, current_gcd);
}

void euclidean_algorithm_on_tree(struct TreeNode* root) {
    if (root == NULL) return;
    int current_gcd = root->data;
    compute_gcd_tree(root, &current_gcd);
    printf("GCD of Tree: %d\n", current_gcd);
}
```

## Complexity
- **Time Complexity:** O(log(min(a, b))) per pair. O(N * log(min(A))) for N elements.
- **Space Complexity:** O(1) auxiliary space iteratively, O(N) recursively.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.
- Can be highly efficient when paired with the right data structure.

### Negatives:
- Can suffer from performance degradation if used on an incompatible data structure.
- Some advanced algorithms have a steep learning curve or high space overhead.
