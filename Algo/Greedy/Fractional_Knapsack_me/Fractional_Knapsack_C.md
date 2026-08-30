# Fractional Knapsack

## Definition
**What it does:** Fills a knapsack with items using value/weight ratio to maximize total value.

## Identification (Pehchan)
**When to use it / Signature Trait:** Items can be broken into fractions; greedy approach.

---

## Information
`Fractional Knapsack` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Fractional Knapsack` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

struct Item {
    int value, weight;
};

int compare_items(const void* a, const void* b) {
    struct Item* item1 = (struct Item*)a;
    struct Item* item2 = (struct Item*)b;
    double r1 = (double)item1->value / item1->weight;
    double r2 = (double)item2->value / item2->weight;
    if (r1 < r2) return 1;
    if (r1 > r2) return -1;
    return 0;
}

void fractional_knapsack_on_array(struct Item arr[], int n, int W) {
    qsort(arr, n, sizeof(struct Item), compare_items);
    
    double finalValue = 0.0;
    for (int i = 0; i < n; i++) {
        if (W >= arr[i].weight) {
            W -= arr[i].weight;
            finalValue += arr[i].value;
        } else {
            finalValue += arr[i].value * ((double)W / arr[i].weight);
            break;
        }
    }
    printf("Maximum value in Knapsack on Array = %.2f\n", finalValue);
}

int main() {
    struct Item arr[] = {{60, 10}, {100, 20}, {120, 30}};
    int n = sizeof(arr)/sizeof(arr[0]);
    int W = 50;
    fractional_knapsack_on_array(arr, n, W);
    return 0;
}
```

### Linked List Implementation
```c
#include <stdio.h>
#include <stdlib.h>

struct Node {
    int value;
    int weight;
    struct Node* next;
};

// Assuming the linked list is already sorted by value/weight ratio descending
void fractional_knapsack_on_linked_list(struct Node* head, int W) {
    double finalValue = 0.0;
    struct Node* current = head;
    
    while (current != NULL) {
        if (W >= current->weight) {
            W -= current->weight;
            finalValue += current->value;
        } else {
            finalValue += current->value * ((double)W / current->weight);
            break;
        }
        current = current->next;
    }
    printf("Maximum value in Knapsack on Linked List = %.2f\n", finalValue);
}
```

### Tree Implementation
```c
#include <stdio.h>
#include <stdlib.h>

struct TreeNode {
    int value;
    int weight;
    struct TreeNode *left, *right;
};

// In-order traversal of a BST sorted by value/weight ratio descending
void inorder_knapsack(struct TreeNode* root, int* W, double* finalValue) {
    if (root == NULL || *W == 0) return;
    
    inorder_knapsack(root->left, W, finalValue);
    
    if (*W == 0) return;
    
    if (*W >= root->weight) {
        *W -= root->weight;
        *finalValue += root->value;
    } else {
        *finalValue += root->value * ((double)*W / root->weight);
        *W = 0;
    }
    
    inorder_knapsack(root->right, W, finalValue);
}

void fractional_knapsack_on_tree(struct TreeNode* root, int W) {
    double finalValue = 0.0;
    inorder_knapsack(root, &W, &finalValue);
    printf("Maximum value in Knapsack on Tree = %.2f\n", finalValue);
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
