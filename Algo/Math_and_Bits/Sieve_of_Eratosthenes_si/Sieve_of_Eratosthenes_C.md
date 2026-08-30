# Sieve of Eratosthenes

## Definition
**What it does:** Generates all prime numbers up to a specified limit efficiently.

## Identification (Pehchan)
**When to use it / Signature Trait:** Finding all primes up to N; math and number theory problems.

---

## Information
`Sieve of Eratosthenes` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Sieve of Eratosthenes` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

void sieve_of_eratosthenes_on_array(int n) {
    bool* is_prime = (bool*)malloc((n + 1) * sizeof(bool));
    for (int i = 0; i <= n; i++) is_prime[i] = true;
    is_prime[0] = is_prime[1] = false;
    
    for (int p = 2; p * p <= n; p++) {
        if (is_prime[p]) {
            for (int i = p * p; i <= n; i += p)
                is_prime[i] = false;
        }
    }
    
    printf("Primes up to %d in Array: ", n);
    for (int p = 2; p <= n; p++) {
        if (is_prime[p]) printf("%d ", p);
    }
    printf("\n");
    free(is_prime);
}

int main() {
    sieve_of_eratosthenes_on_array(50);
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

void sieve_of_eratosthenes_on_linked_list(int n) {
    bool* is_prime = (bool*)malloc((n + 1) * sizeof(bool));
    for (int i = 0; i <= n; i++) is_prime[i] = true;
    is_prime[0] = is_prime[1] = false;
    
    for (int p = 2; p * p <= n; p++) {
        if (is_prime[p]) {
            for (int i = p * p; i <= n; i += p)
                is_prime[i] = false;
        }
    }
    
    struct Node* head = NULL;
    struct Node* tail = NULL;
    for (int p = 2; p <= n; p++) {
        if (is_prime[p]) {
            struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
            newNode->data = p;
            newNode->next = NULL;
            if (head == NULL) {
                head = newNode;
                tail = newNode;
            } else {
                tail->next = newNode;
                tail = newNode;
            }
        }
    }
    
    printf("Primes in Linked List: ");
    struct Node* curr = head;
    while (curr != NULL) {
        printf("%d ", curr->data);
        struct Node* temp = curr;
        curr = curr->next;
        free(temp);
    }
    printf("\n");
    free(is_prime);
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

struct TreeNode* insert(struct TreeNode* root, int data) {
    if (root == NULL) {
        struct TreeNode* newNode = (struct TreeNode*)malloc(sizeof(struct TreeNode));
        newNode->data = data;
        newNode->left = newNode->right = NULL;
        return newNode;
    }
    if (data < root->data) root->left = insert(root->left, data);
    else root->right = insert(root->right, data);
    return root;
}

void inorder(struct TreeNode* root) {
    if (root != NULL) {
        inorder(root->left);
        printf("%d ", root->data);
        inorder(root->right);
    }
}

void sieve_of_eratosthenes_on_tree(int n) {
    bool* is_prime = (bool*)malloc((n + 1) * sizeof(bool));
    for (int i = 0; i <= n; i++) is_prime[i] = true;
    is_prime[0] = is_prime[1] = false;
    
    for (int p = 2; p * p <= n; p++) {
        if (is_prime[p]) {
            for (int i = p * p; i <= n; i += p)
                is_prime[i] = false;
        }
    }
    
    struct TreeNode* root = NULL;
    for (int p = 2; p <= n; p++) {
        if (is_prime[p]) {
            root = insert(root, p);
        }
    }
    
    printf("Primes in Tree: ");
    inorder(root);
    printf("\n");
    
    // Memory cleanup omitted for brevity
    free(is_prime);
}
```

## Complexity
- **Time Complexity:** O(N log log N) to generate.
- **Space Complexity:** O(N) for boolean array and data structures.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.
- Can be highly efficient when paired with the right data structure.

### Negatives:
- Can suffer from performance degradation if used on an incompatible data structure.
- Some advanced algorithms have a steep learning curve or high space overhead.
