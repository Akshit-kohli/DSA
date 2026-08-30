# Kosarajus Algorithm

## Definition
**What it does:** Finds SCCs using two passes of DFS and graph transposition.

## Identification (Pehchan)
**When to use it / Signature Trait:** Easier to implement SCC algorithm compared to Tarjan.

---

## Information
`Kosarajus Algorithm` is a classic algorithm in computer science for finding strongly connected components in a directed graph.

## C Implementation

### Array Implementation (Adjacency Matrix)
```c
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

#define MAX_NODES 100

void dfs1_matrix(int u, int n, int adj[MAX_NODES][MAX_NODES], bool visited[], int stack[], int* top) {
    visited[u] = true;
    for (int v = 0; v < n; ++v) {
        if (adj[u][v] && !visited[v]) {
            dfs1_matrix(v, n, adj, visited, stack, top);
        }
    }
    stack[++(*top)] = u;
}

void dfs2_matrix(int u, int n, int rev_adj[MAX_NODES][MAX_NODES], bool visited[]) {
    visited[u] = true;
    printf("%d ", u);
    for (int v = 0; v < n; ++v) {
        if (rev_adj[u][v] && !visited[v]) {
            dfs2_matrix(v, n, rev_adj, visited);
        }
    }
}

void kosaraju_matrix(int n, int adj[MAX_NODES][MAX_NODES]) {
    bool visited[MAX_NODES] = {false};
    int stack[MAX_NODES];
    int top = -1;

    for (int i = 0; i < n; ++i) {
        if (!visited[i]) {
            dfs1_matrix(i, n, adj, visited, stack, &top);
        }
    }

    int rev_adj[MAX_NODES][MAX_NODES] = {0};
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            rev_adj[j][i] = adj[i][j];
        }
    }

    for (int i = 0; i < n; ++i) {
        visited[i] = false;
    }

    printf("Strongly Connected Components (Matrix):\n");
    while (top >= 0) {
        int u = stack[top--];
        if (!visited[u]) {
            dfs2_matrix(u, n, rev_adj, visited);
            printf("\n");
        }
    }
}

int main_matrix() {
    int n = 5;
    int adj[MAX_NODES][MAX_NODES] = {0};
    adj[0][1] = 1;
    adj[1][2] = 1;
    adj[2][0] = 1;
    adj[2][3] = 1;
    adj[3][4] = 1;
    adj[4][3] = 1;

    kosaraju_matrix(n, adj);
    return 0;
}
```

### Linked List Implementation (Adjacency List)
```c
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

#define MAX_NODES 100

struct Node {
    int vertex;
    struct Node* next;
};

struct Node* create_node(int v) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->vertex = v;
    newNode->next = NULL;
    return newNode;
}

void add_edge(struct Node* adj[], int u, int v) {
    struct Node* newNode = create_node(v);
    newNode->next = adj[u];
    adj[u] = newNode;
}

void dfs1_list(int u, struct Node* adj[], bool visited[], int stack[], int* top) {
    visited[u] = true;
    struct Node* temp = adj[u];
    while (temp != NULL) {
        int v = temp->vertex;
        if (!visited[v]) {
            dfs1_list(v, adj, visited, stack, top);
        }
        temp = temp->next;
    }
    stack[++(*top)] = u;
}

void dfs2_list(int u, struct Node* rev_adj[], bool visited[]) {
    visited[u] = true;
    printf("%d ", u);
    struct Node* temp = rev_adj[u];
    while (temp != NULL) {
        int v = temp->vertex;
        if (!visited[v]) {
            dfs2_list(v, rev_adj, visited);
        }
        temp = temp->next;
    }
}

void kosaraju_list(int n, struct Node* adj[]) {
    bool visited[MAX_NODES] = {false};
    int stack[MAX_NODES];
    int top = -1;

    for (int i = 0; i < n; ++i) {
        if (!visited[i]) {
            dfs1_list(i, adj, visited, stack, &top);
        }
    }

    struct Node* rev_adj[MAX_NODES] = {NULL};
    for (int u = 0; u < n; ++u) {
        struct Node* temp = adj[u];
        while (temp != NULL) {
            add_edge(rev_adj, temp->vertex, u);
            temp = temp->next;
        }
    }

    for (int i = 0; i < n; ++i) {
        visited[i] = false;
    }

    printf("Strongly Connected Components (List):\n");
    while (top >= 0) {
        int u = stack[top--];
        if (!visited[u]) {
            dfs2_list(u, rev_adj, visited);
            printf("\n");
        }
    }
}

int main() {
    int n = 5;
    struct Node* adj[MAX_NODES] = {NULL};
    
    add_edge(adj, 0, 1);
    add_edge(adj, 1, 2);
    add_edge(adj, 2, 0);
    add_edge(adj, 2, 3);
    add_edge(adj, 3, 4);
    add_edge(adj, 4, 3);

    kosaraju_list(n, adj);
    return 0;
}
```

## Complexity
- **Time Complexity:** O(V+E)
- **Space Complexity:** O(V) for visited arrays, call stacks, and explicit graph transpositions.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.
- Linear time complexity relative to the number of vertices and edges.

### Negatives:
- Requires two passes of DFS.
- Needs extra space or time to transpose the graph.
