# Kruskals MST

## Definition
**What it does:** Builds a Minimum Spanning Tree by sorting edges and adding them if they don't form a cycle.

## Identification (Pehchan)
**When to use it / Signature Trait:** Sparse graphs; finding the cheapest way to connect all nodes.

---

## Information
`Kruskals MST` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Kruskals MST` could be adapted for Arrays (Adjacency Matrix), Linked Lists (Adjacency List), and Trees.

## C Implementation

### Array Implementation (Adjacency Matrix)
```c
#include <stdio.h>
#include <stdlib.h>

struct Edge {
    int u, v, weight;
};

int compare_edges(const void* a, const void* b) {
    return ((struct Edge*)a)->weight - ((struct Edge*)b)->weight;
}

int find(int parent[], int i) {
    if (parent[i] == i) return i;
    return parent[i] = find(parent, parent[i]);
}

void unite(int parent[], int rank[], int i, int j) {
    int root_i = find(parent, i);
    int root_j = find(parent, j);
    if (root_i != root_j) {
        if (rank[root_i] < rank[root_j]) parent[root_i] = root_j;
        else if (rank[root_i] > rank[root_j]) parent[root_j] = root_i;
        else {
            parent[root_j] = root_i;
            rank[root_i]++;
        }
    }
}

void kruskals_mst_on_array(int** adjMatrix, int n) {
    struct Edge* edges = (struct Edge*)malloc(n * n * sizeof(struct Edge));
    int edge_count = 0;
    
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            if (adjMatrix[i][j] != 0) {
                edges[edge_count].u = i;
                edges[edge_count].v = j;
                edges[edge_count].weight = adjMatrix[i][j];
                edge_count++;
            }
        }
    }
    
    qsort(edges, edge_count, sizeof(struct Edge), compare_edges);
    
    int* parent = (int*)malloc(n * sizeof(int));
    int* rank = (int*)calloc(n, sizeof(int));
    for (int i = 0; i < n; i++) parent[i] = i;
    
    int mst_weight = 0;
    printf("Edges in MST (Adjacency Matrix):\n");
    for (int i = 0; i < edge_count; i++) {
        int u = edges[i].u;
        int v = edges[i].v;
        if (find(parent, u) != find(parent, v)) {
            unite(parent, rank, u, v);
            mst_weight += edges[i].weight;
            printf("%d - %d : %d\n", u, v, edges[i].weight);
        }
    }
    printf("Total MST Weight: %d\n", mst_weight);
    
    free(edges);
    free(parent);
    free(rank);
}

int main() {
    int n = 5;
    int data[5][5] = {
        {0, 2, 0, 6, 0},
        {2, 0, 3, 8, 5},
        {0, 3, 0, 0, 7},
        {6, 8, 0, 0, 9},
        {0, 5, 7, 9, 0},
    };
    int** adjMatrix = (int**)malloc(n * sizeof(int*));
    for (int i = 0; i < n; i++) {
        adjMatrix[i] = data[i];
    }
    kruskals_mst_on_array(adjMatrix, n);
    free(adjMatrix);
    return 0;
}
```

### Linked List Implementation (Adjacency List)
```c
#include <stdio.h>
#include <stdlib.h>

struct AdjListNode {
    int dest;
    int weight;
    struct AdjListNode* next;
};

struct AdjList {
    struct AdjListNode* head;
};

struct Graph {
    int V;
    struct AdjList* array;
};

struct Edge {
    int u, v, weight;
};

int compare_edges_list(const void* a, const void* b) {
    return ((struct Edge*)a)->weight - ((struct Edge*)b)->weight;
}

int find_list(int parent[], int i) {
    if (parent[i] == i) return i;
    return parent[i] = find_list(parent, parent[i]);
}

void unite_list(int parent[], int rank[], int i, int j) {
    int root_i = find_list(parent, i);
    int root_j = find_list(parent, j);
    if (root_i != root_j) {
        if (rank[root_i] < rank[root_j]) parent[root_i] = root_j;
        else if (rank[root_i] > rank[root_j]) parent[root_j] = root_i;
        else {
            parent[root_j] = root_i;
            rank[root_i]++;
        }
    }
}

void kruskals_mst_on_linked_list(struct Graph* graph) {
    int V = graph->V;
    struct Edge* edges = (struct Edge*)malloc(V * V * sizeof(struct Edge));
    int edge_count = 0;
    
    for (int u = 0; u < V; u++) {
        struct AdjListNode* pCrawl = graph->array[u].head;
        while (pCrawl != NULL) {
            if (u < pCrawl->dest) {
                edges[edge_count].u = u;
                edges[edge_count].v = pCrawl->dest;
                edges[edge_count].weight = pCrawl->weight;
                edge_count++;
            }
            pCrawl = pCrawl->next;
        }
    }
    
    qsort(edges, edge_count, sizeof(struct Edge), compare_edges_list);
    
    int* parent = (int*)malloc(V * sizeof(int));
    int* rank = (int*)calloc(V, sizeof(int));
    for (int i = 0; i < V; i++) parent[i] = i;
    
    int mst_weight = 0;
    printf("Edges in MST (Adjacency List):\n");
    for (int i = 0; i < edge_count; i++) {
        int u = edges[i].u;
        int v = edges[i].v;
        if (find_list(parent, u) != find_list(parent, v)) {
            unite_list(parent, rank, u, v);
            mst_weight += edges[i].weight;
            printf("%d - %d : %d\n", u, v, edges[i].weight);
        }
    }
    printf("Total MST Weight: %d\n", mst_weight);
    
    free(edges);
    free(parent);
    free(rank);
}
```

### Tree Implementation
```c
#include <stdio.h>

void kruskals_mst_on_tree() {
    printf("A tree is already an MST. Kruskals yields the same tree.\n");
}
```

## Complexity
- **Time Complexity:** O(E log E) or O(E log V)
- **Space Complexity:** O(V + E)

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.
- Can be highly efficient when paired with the right data structure.

### Negatives:
- Can suffer from performance degradation if used on an incompatible data structure.
- Some advanced algorithms have a steep learning curve or high space overhead.
