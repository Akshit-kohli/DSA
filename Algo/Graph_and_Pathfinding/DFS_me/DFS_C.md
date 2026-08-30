# DFS

## Definition
**What it does:** Explores a graph by going as deep as possible before backtracking.

## Identification (Pehchan)
**When to use it / Signature Trait:** Topological sorting; cycle detection; exploring all paths.

---

## Information
`DFS` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `DFS` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

#define V 4

void dfs_array_util(int u, int adj[V][V], bool visited[V]) {
    visited[u] = true;
    printf("%d ", u);
    for (int v = 0; v < V; v++) {
        if (adj[u][v] == 1 && !visited[v]) {
            dfs_array_util(v, adj, visited);
        }
    }
}

void dfs_on_array(int adj[V][V]) {
    bool visited[V] = {false};
    printf("DFS (Adjacency Matrix): ");
    for (int i = 0; i < V; i++) {
        if (!visited[i]) {
            dfs_array_util(i, adj, visited);
        }
    }
    printf("\n");
}

int main() {
    int adj[V][V] = {
        {0, 1, 1, 0},
        {1, 0, 0, 1},
        {1, 0, 0, 1},
        {0, 1, 1, 0}
    };
    dfs_on_array(adj);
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

void addEdge(struct Node* adj[], int u, int v) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->data = v;
    newNode->next = adj[u];
    adj[u] = newNode;
}

void dfs_list_util(int u, struct Node* adj[], bool visited[]) {
    visited[u] = true;
    printf("%d ", u);
    struct Node* temp = adj[u];
    while (temp != NULL) {
        int v = temp->data;
        if (!visited[v]) {
            dfs_list_util(v, adj, visited);
        }
        temp = temp->next;
    }
}

void dfs_on_linked_list(struct Node* adj[], int n) {
    bool visited[100] = {false};
    printf("DFS (Adjacency List): ");
    for (int i = 0; i < n; i++) {
        if (!visited[i]) {
            dfs_list_util(i, adj, visited);
        }
    }
    printf("\n");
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

struct TreeNode* createNode(int data) {
    struct TreeNode* newNode = (struct TreeNode*)malloc(sizeof(struct TreeNode));
    newNode->data = data;
    newNode->left = newNode->right = NULL;
    return newNode;
}

void dfs_on_tree(struct TreeNode* root) {
    if (root == NULL) return;
    printf("%d ", root->data);
    dfs_on_tree(root->left);
    dfs_on_tree(root->right);
}

void run_tree_dfs() {
    struct TreeNode* root = createNode(1);
    root->left = createNode(2);
    root->right = createNode(3);
    printf("DFS (Tree): ");
    dfs_on_tree(root);
    printf("\n");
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
