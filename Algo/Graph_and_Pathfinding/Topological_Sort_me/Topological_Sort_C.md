# Topological Sort

## Definition
**What it does:** Linearly orders vertices of a Directed Acyclic Graph (DAG) based on dependencies.

## Identification (Pehchan)
**When to use it / Signature Trait:** Task scheduling; course prerequisites; dependency resolution.

---

## Information
`Topological Sort` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Topological Sort` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

void topological_sort_on_array(int V, int adj[V][V]) {
    int* inDegree = (int*)calloc(V, sizeof(int));
    for (int i = 0; i < V; ++i) {
        for (int j = 0; j < V; ++j) {
            if (adj[i][j]) {
                inDegree[j]++;
            }
        }
    }

    int* queue = (int*)malloc(V * sizeof(int));
    int front = 0, rear = 0;

    for (int i = 0; i < V; ++i) {
        if (inDegree[i] == 0) {
            queue[rear++] = i;
        }
    }

    int count = 0;
    int* topoOrder = (int*)malloc(V * sizeof(int));

    while (front < rear) {
        int u = queue[front++];
        topoOrder[count++] = u;

        for (int v = 0; v < V; ++v) {
            if (adj[u][v]) {
                inDegree[v]--;
                if (inDegree[v] == 0) {
                    queue[rear++] = v;
                }
            }
        }
    }

    printf("Topological Sort (Adjacency Matrix): ");
    for (int i = 0; i < count; ++i) {
        printf("%d ", topoOrder[i]);
    }
    printf("\n");

    free(inDegree);
    free(queue);
    free(topoOrder);
}

int main() {
    int V = 5;
    int adj[5][5] = {
        {0, 1, 0, 0, 0},
        {0, 0, 1, 0, 0},
        {0, 0, 0, 1, 1},
        {0, 0, 0, 0, 0},
        {0, 0, 0, 1, 0}
    };
    topological_sort_on_array(V, adj);
    return 0;
}
```

### Linked List Implementation
```c
#include <stdio.h>
#include <stdlib.h>

struct Node {
    int vertex;
    struct Node* next;
};

void addEdge(struct Node** adj, int u, int v) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->vertex = v;
    newNode->next = adj[u];
    adj[u] = newNode;
}

void topological_sort_on_linked_list(struct Node** adj, int V) {
    int* inDegree = (int*)calloc(V, sizeof(int));
    for (int i = 0; i < V; ++i) {
        struct Node* temp = adj[i];
        while (temp != NULL) {
            inDegree[temp->vertex]++;
            temp = temp->next;
        }
    }

    int* queue = (int*)malloc(V * sizeof(int));
    int front = 0, rear = 0;

    for (int i = 0; i < V; ++i) {
        if (inDegree[i] == 0) {
            queue[rear++] = i;
        }
    }

    int count = 0;
    int* topoOrder = (int*)malloc(V * sizeof(int));

    while (front < rear) {
        int u = queue[front++];
        topoOrder[count++] = u;

        struct Node* temp = adj[u];
        while (temp != NULL) {
            int v = temp->vertex;
            inDegree[v]--;
            if (inDegree[v] == 0) {
                queue[rear++] = v;
            }
            temp = temp->next;
        }
    }

    printf("Topological Sort (Adjacency List): ");
    for (int i = 0; i < count; ++i) {
        printf("%d ", topoOrder[i]);
    }
    printf("\n");

    free(inDegree);
    free(queue);
    free(topoOrder);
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

// Topological Sort on a directed tree (root to leaves) is equivalent to Pre-order traversal
void topological_sort_on_tree(struct TreeNode* root) {
    if (root == NULL) return;
    printf("%d ", root->data);
    topological_sort_on_tree(root->left);
    topological_sort_on_tree(root->right);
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
