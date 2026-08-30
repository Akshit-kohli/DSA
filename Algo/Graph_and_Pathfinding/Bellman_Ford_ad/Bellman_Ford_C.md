# Bellman Ford

## Definition
**What it does:** Finds the shortest path from a source node to all others, handling negative edge weights.

## Identification (Pehchan)
**When to use it / Signature Trait:** Graphs with negative weights; detecting negative weight cycles.

---

## Information
`Bellman Ford` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Bellman Ford` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

#define V 4
#define INF 99999

void bellman_ford_on_array(int adj[V][V], int src) {
    int dist[V];
    for (int i = 0; i < V; i++) dist[i] = INF;
    dist[src] = 0;
    
    for (int i = 0; i < V - 1; i++) {
        for (int u = 0; u < V; u++) {
            for (int v = 0; v < V; v++) {
                if (adj[u][v] != 0 && dist[u] != INF && dist[u] + adj[u][v] < dist[v]) {
                    dist[v] = dist[u] + adj[u][v];
                }
            }
        }
    }
    
    printf("Bellman Ford (Array): ");
    for (int i = 0; i < V; i++) printf("%d ", dist[i]);
    printf("\n");
}

int main() {
    int adj[V][V] = {
        {0, 4, 0, 5},
        {0, 0, 0, 0},
        {0, -10, 0, 0},
        {0, 0, 3, 0}
    };
    bellman_ford_on_array(adj, 0);
    return 0;
}
```

### Linked List Implementation
```c
#include <stdio.h>
#include <stdlib.h>

#define INF 99999

struct EdgeNode {
    int to, weight;
    struct EdgeNode* next;
};

void addEdge(struct EdgeNode* adj[], int u, int v, int w) {
    struct EdgeNode* newNode = (struct EdgeNode*)malloc(sizeof(struct EdgeNode));
    newNode->to = v;
    newNode->weight = w;
    newNode->next = adj[u];
    adj[u] = newNode;
}

void bellman_ford_on_linked_list(struct EdgeNode* adj[], int n, int src) {
    int dist[100];
    for (int i = 0; i < n; i++) dist[i] = INF;
    dist[src] = 0;
    
    for (int i = 0; i < n - 1; i++) {
        for (int u = 0; u < n; u++) {
            struct EdgeNode* temp = adj[u];
            while (temp) {
                int v = temp->to;
                int w = temp->weight;
                if (dist[u] != INF && dist[u] + w < dist[v]) {
                    dist[v] = dist[u] + w;
                }
                temp = temp->next;
            }
        }
    }
    
    printf("Bellman Ford (Linked List): ");
    for (int i = 0; i < n; i++) printf("%d ", dist[i]);
    printf("\n");
}
```

### Tree Implementation
```c
#include <stdio.h>
#include <stdlib.h>

#define INF 99999

struct TreeNode {
    int id;
    int weightToLeft, weightToRight;
    struct TreeNode *left, *right;
};

struct Edge {
    int u, v, w;
};

void getEdges(struct TreeNode* root, struct Edge edges[], int* edgeCount) {
    if (!root) return;
    if (root->left) {
        edges[*edgeCount].u = root->id;
        edges[*edgeCount].v = root->left->id;
        edges[*edgeCount].w = root->weightToLeft;
        (*edgeCount)++;
        getEdges(root->left, edges, edgeCount);
    }
    if (root->right) {
        edges[*edgeCount].u = root->id;
        edges[*edgeCount].v = root->right->id;
        edges[*edgeCount].w = root->weightToRight;
        (*edgeCount)++;
        getEdges(root->right, edges, edgeCount);
    }
}

void bellman_ford_on_tree(struct TreeNode* root, int n, int src) {
    struct Edge edges[100];
    int edgeCount = 0;
    getEdges(root, edges, &edgeCount);
    
    int dist[100];
    for(int i = 0; i < n; i++) dist[i] = INF;
    dist[src] = 0;
    
    for(int i = 0; i < n - 1; i++) {
        for(int j = 0; j < edgeCount; j++) {
            int u = edges[j].u, v = edges[j].v, w = edges[j].w;
            if (dist[u] != INF && dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;
            }
        }
    }
    
    printf("Bellman Ford (Tree): ");
    for(int i = 0; i < n; i++) printf("%d ", dist[i]);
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
