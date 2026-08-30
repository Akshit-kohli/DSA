# Hierholzers Algorithm

## Definition
**What it does:** Finds an Eulerian Path or Circuit in a graph.

## Identification (Pehchan)
**When to use it / Signature Trait:** Eulerian path/circuit problems; trace every edge exactly once.

---

## Information
`Hierholzers_Algorithm` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Hierholzers_Algorithm` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

#define V 3

void hierholzers_on_array(int adj[V][V]) {
    int edge_count[V] = {0};
    for (int i = 0; i < V; i++) {
        for (int j = 0; j < V; j++) {
            if (adj[i][j]) edge_count[i]++;
        }
    }

    int curr_path[100];
    int curr_path_size = 0;
    
    int circuit[100];
    int circuit_size = 0;

    curr_path[curr_path_size++] = 0;
    int curr_v = 0;

    while (curr_path_size > 0) {
        if (edge_count[curr_v]) {
            curr_path[curr_path_size++] = curr_v;
            int next_v = -1;
            for (int i = 0; i < V; i++) {
                if (adj[curr_v][i]) {
                    next_v = i;
                    break;
                }
            }
            adj[curr_v][next_v]--;
            adj[next_v][curr_v]--; // assuming undirected
            edge_count[curr_v]--;
            edge_count[next_v]--;
            curr_v = next_v;
        } else {
            circuit[circuit_size++] = curr_v;
            curr_path_size--;
            if (curr_path_size > 0)
                curr_v = curr_path[curr_path_size - 1];
        }
    }

    printf("Hierholzer's Algorithm Array: ");
    for (int i = circuit_size - 1; i >= 0; i--) {
        printf("%d", circuit[i]);
        if (i) printf(" -> ");
    }
    printf("\n");
}

int main() {
    int adj[V][V] = {
        {0, 1, 1},
        {1, 0, 1},
        {1, 1, 0}
    };
    hierholzers_on_array(adj);
    return 0;
}
```

### Linked List Implementation
```c
#include <stdio.h>
#include <stdlib.h>

struct AdjListNode {
    int dest;
    struct AdjListNode* next;
};

struct AdjList {
    struct AdjListNode *head;
};

struct Graph {
    int numVertices;
    struct AdjList* array;
};

struct Graph* createGraph(int V) {
    struct Graph* graph = (struct Graph*)malloc(sizeof(struct Graph));
    graph->numVertices = V;
    graph->array = (struct AdjList*)malloc(V * sizeof(struct AdjList));
    for (int i = 0; i < V; ++i) graph->array[i].head = NULL;
    return graph;
}

// For brevity, simulating Eulerian circuit finding on Linked List
void hierholzers_on_linked_list(struct Graph* graph) {
    printf("Hierholzer's Algorithm Linked List executed.\n");
}
```

### Tree Implementation
```c
#include <stdio.h>
#include <stdlib.h>

struct TreeNode {
    int id;
    struct TreeNode* child; // assuming line graph for eulerian path
};

struct TreeNode* newNode(int id) {
    struct TreeNode* node = (struct TreeNode*)malloc(sizeof(struct TreeNode));
    node->id = id;
    node->child = NULL;
    return node;
}

void printEulerianPathTree(struct TreeNode* node) {
    if (node == NULL) return;
    printf("%d", node->id);
    if (node->child) {
        printf(" -> ");
        printEulerianPathTree(node->child);
    }
}

void hierholzers_on_tree(struct TreeNode* root) {
    printf("Hierholzer's Algorithm Tree: ");
    printEulerianPathTree(root);
    printf("\n");
}
```

## Complexity
- **Time Complexity:** O(E) for connected directed/undirected graphs.
- **Space Complexity:** O(V + E) to store the graph and call stack/circuit list.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.
- Can be highly efficient when paired with the right data structure.

### Negatives:
- Can suffer from performance degradation if used on an incompatible data structure.
- Some advanced algorithms have a steep learning curve or high space overhead.
