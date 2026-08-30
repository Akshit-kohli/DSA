# Tarjans Algorithm

## Definition
**What it does:** Finds Strongly Connected Components (SCCs) in a directed graph using a single DFS.

## Identification (Pehchan)
**When to use it / Signature Trait:** Graph connectivity; analyzing cyclic dependencies.

---

## Information
`Tarjans Algorithm` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Tarjans Algorithm` could be adapted for Arrays (Adjacency Matrix), Linked Lists (Adjacency List), and Trees.

## C Implementation

### Array Implementation (Adjacency Matrix)
```c
#include <stdio.h>
#include <stdlib.h>

void tarjan_matrix_dfs(int u, int n, int** adj, int* disc, int* low, int* stack, int* top, int* in_stack, int* time) {
    disc[u] = low[u] = ++(*time);
    stack[++(*top)] = u;
    in_stack[u] = 1;

    for (int v = 0; v < n; ++v) {
        if (adj[u][v]) {
            if (disc[v] == -1) {
                tarjan_matrix_dfs(v, n, adj, disc, low, stack, top, in_stack, time);
                if (low[v] < low[u]) low[u] = low[v];
            } else if (in_stack[v]) {
                if (disc[v] < low[u]) low[u] = disc[v];
            }
        }
    }

    if (low[u] == disc[u]) {
        printf("SCC: ");
        while (1) {
            int v = stack[(*top)--];
            in_stack[v] = 0;
            printf("%d ", v);
            if (u == v) break;
        }
        printf("\n");
    }
}

void tarjans_algorithm_on_matrix(int** adj, int n) {
    int* disc = (int*)malloc(n * sizeof(int));
    int* low = (int*)malloc(n * sizeof(int));
    int* stack = (int*)malloc(n * sizeof(int));
    int* in_stack = (int*)malloc(n * sizeof(int));
    int top = -1;
    int time = 0;

    for (int i = 0; i < n; ++i) {
        disc[i] = -1;
        low[i] = -1;
        in_stack[i] = 0;
    }

    for (int i = 0; i < n; ++i) {
        if (disc[i] == -1) {
            tarjan_matrix_dfs(i, n, adj, disc, low, stack, &top, in_stack, &time);
        }
    }

    free(disc); free(low); free(stack); free(in_stack);
}

int main() {
    int n = 5;
    int** adj = (int**)malloc(n * sizeof(int*));
    for (int i = 0; i < n; ++i) {
        adj[i] = (int*)calloc(n, sizeof(int));
    }
    adj[0][1] = 1;
    adj[1][2] = 1;
    adj[2][0] = 1;
    adj[2][3] = 1;
    adj[3][4] = 1;
    
    tarjans_algorithm_on_matrix(adj, n);
    
    for (int i = 0; i < n; ++i) free(adj[i]);
    free(adj);
    return 0;
}
```

### Linked List Implementation (Adjacency List)
```c
#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node* next;
};

void tarjan_list_dfs(int u, struct Node** adj, int* disc, int* low, int* stack, int* top, int* in_stack, int* time) {
    disc[u] = low[u] = ++(*time);
    stack[++(*top)] = u;
    in_stack[u] = 1;

    struct Node* curr = adj[u];
    while (curr != NULL) {
        int v = curr->data;
        if (disc[v] == -1) {
            tarjan_list_dfs(v, adj, disc, low, stack, top, in_stack, time);
            if (low[v] < low[u]) low[u] = low[v];
        } else if (in_stack[v]) {
            if (disc[v] < low[u]) low[u] = disc[v];
        }
        curr = curr->next;
    }

    if (low[u] == disc[u]) {
        printf("SCC: ");
        while (1) {
            int v = stack[(*top)--];
            in_stack[v] = 0;
            printf("%d ", v);
            if (u == v) break;
        }
        printf("\n");
    }
}

void tarjans_algorithm_on_list(struct Node** adj, int n) {
    int* disc = (int*)malloc(n * sizeof(int));
    int* low = (int*)malloc(n * sizeof(int));
    int* stack = (int*)malloc(n * sizeof(int));
    int* in_stack = (int*)malloc(n * sizeof(int));
    int top = -1;
    int time = 0;

    for (int i = 0; i < n; ++i) {
        disc[i] = -1;
        low[i] = -1;
        in_stack[i] = 0;
    }

    for (int i = 0; i < n; ++i) {
        if (disc[i] == -1) {
            tarjan_list_dfs(i, adj, disc, low, stack, &top, in_stack, &time);
        }
    }

    free(disc); free(low); free(stack); free(in_stack);
}

void add_edge(struct Node** adj, int u, int v) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->data = v;
    newNode->next = adj[u];
    adj[u] = newNode;
}

int main() {
    int n = 5;
    struct Node** adj = (struct Node**)calloc(n, sizeof(struct Node*));
    add_edge(adj, 0, 1);
    add_edge(adj, 1, 2);
    add_edge(adj, 2, 0);
    add_edge(adj, 2, 3);
    add_edge(adj, 3, 4);
    
    tarjans_algorithm_on_list(adj, n);
    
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

// In a Tree (which is a Directed Acyclic Graph), each node forms its own Strongly Connected Component.
void tarjans_algorithm_on_tree(struct TreeNode* root) {
    if (!root) return;
    printf("SCC: %d\n", root->data);
    tarjans_algorithm_on_tree(root->left);
    tarjans_algorithm_on_tree(root->right);
}

int main() {
    struct TreeNode* root = (struct TreeNode*)malloc(sizeof(struct TreeNode));
    root->data = 1;
    root->left = (struct TreeNode*)malloc(sizeof(struct TreeNode));
    root->left->data = 2;
    root->left->left = root->left->right = NULL;
    root->right = (struct TreeNode*)malloc(sizeof(struct TreeNode));
    root->right->data = 3;
    root->right->left = root->right->right = NULL;
    
    tarjans_algorithm_on_tree(root);
    
    return 0;
}
```

## Complexity
- **Time Complexity:** O(V+E) for graphs, where V is the number of vertices and E is the number of edges.
- **Space Complexity:** O(V) for the recursive call stack and auxiliary structures.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems (finding SCCs).
- Highly efficient and finds SCCs in a single pass of DFS.

### Negatives:
- The recursive nature can lead to stack overflow on very deep graphs.
- Requires multiple auxiliary arrays which can increase the space overhead in memory-constrained environments.
