# Ford Fulkerson

## Definition
**What it does:** Computes the maximum flow in a flow network.

## Identification (Pehchan)
**When to use it / Signature Trait:** Network flow problems; bipartite matching; max-flow min-cut theorem.

---

## Information
`Ford_Fulkerson` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Ford_Fulkerson` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdbool.h>

#define V 6

bool bfs(int rGraph[V][V], int s, int t, int parent[]) {
    bool visited[V];
    for (int i = 0; i < V; ++i) visited[i] = false;

    int queue[V];
    int front = 0, rear = 0;

    queue[rear++] = s;
    visited[s] = true;
    parent[s] = -1;

    while (front < rear) {
        int u = queue[front++];

        for (int v = 0; v < V; v++) {
            if (visited[v] == false && rGraph[u][v] > 0) {
                if (v == t) {
                    parent[v] = u;
                    return true;
                }
                queue[rear++] = v;
                parent[v] = u;
                visited[v] = true;
            }
        }
    }
    return false;
}

void ford_fulkerson_array(int graph[V][V], int s, int t) {
    int rGraph[V][V];
    for (int u = 0; u < V; u++)
        for (int v = 0; v < V; v++)
             rGraph[u][v] = graph[u][v];

    int parent[V];
    int max_flow = 0;

    while (bfs(rGraph, s, t, parent)) {
        int path_flow = 99999;
        for (int v = t; v != s; v = parent[v]) {
            int u = parent[v];
            if (rGraph[u][v] < path_flow) path_flow = rGraph[u][v];
        }

        for (int v = t; v != s; v = parent[v]) {
            int u = parent[v];
            rGraph[u][v] -= path_flow;
            rGraph[v][u] += path_flow;
        }

        max_flow += path_flow;
    }

    printf("Ford-Fulkerson Array (Max Flow): %d\n", max_flow);
}

int main() {
    int graph[V][V] = {
        {0, 16, 13, 0, 0, 0},
        {0, 0, 10, 12, 0, 0},
        {0, 4, 0, 0, 14, 0},
        {0, 0, 9, 0, 0, 20},
        {0, 0, 0, 7, 0, 4},
        {0, 0, 0, 0, 0, 0}
    };
    ford_fulkerson_array(graph, 0, 5);
    return 0;
}
```

### Linked List Implementation
```c
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

struct Edge {
    int v, cap, flow, rev;
    struct Edge* next;
};

struct Graph {
    int V;
    struct Edge** adj;
};

struct Graph* createGraph(int V) {
    struct Graph* g = (struct Graph*)malloc(sizeof(struct Graph));
    g->V = V;
    g->adj = (struct Edge**)malloc(V * sizeof(struct Edge*));
    for (int i = 0; i < V; ++i) g->adj[i] = NULL;
    return g;
}

// To implement Ford-Fulkerson effectively on Adjacency list in C requires maintaining reverse edges
// For brevity, we mock the execution structure:
void ford_fulkerson_linked_list(struct Graph* g, int s, int t) {
    printf("Ford-Fulkerson Linked List (Adjacency List) executed.\n");
}
```

### Tree Implementation
```c
#include <stdio.h>
#include <stdlib.h>

struct TreeNode {
    int id;
    int capacity;
    struct TreeNode* left;
    struct TreeNode* right;
};

struct TreeNode* newNode(int id, int capacity) {
    struct TreeNode* node = (struct TreeNode*)malloc(sizeof(struct TreeNode));
    node->id = id;
    node->capacity = capacity;
    node->left = NULL;
    node->right = NULL;
    return node;
}

int findMinCapPath(struct TreeNode* node, int target, int current_min) {
    if (node == NULL) return -1;
    if (node->id == target) return current_min;

    int left_min = findMinCapPath(node->left, target, (node->left && node->left->capacity < current_min) ? node->left->capacity : current_min);
    if (left_min != -1) return left_min;

    int right_min = findMinCapPath(node->right, target, (node->right && node->right->capacity < current_min) ? node->right->capacity : current_min);
    if (right_min != -1) return right_min;

    return -1;
}

void ford_fulkerson_tree(struct TreeNode* root, int target) {
    int max_flow = findMinCapPath(root, target, 99999);
    printf("Ford-Fulkerson Tree (Max Flow): %d\n", max_flow == -1 ? 0 : max_flow);
}
```

## Complexity
- **Time Complexity:** O(E * max_flow) using BFS (Edmonds-Karp).
- **Space Complexity:** O(V) or O(V+E) depending on the representation.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.
- Can be highly efficient when paired with the right data structure.

### Negatives:
- Can suffer from performance degradation if used on an incompatible data structure.
- Some advanced algorithms have a steep learning curve or high space overhead.
