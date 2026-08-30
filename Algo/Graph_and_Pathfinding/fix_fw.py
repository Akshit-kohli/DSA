fw_cpp = """# Floyd Warshall in C++

## Definition & Identification
- **Definition:** Finds all-pairs shortest paths in a directed weighted graph.
- **Pehchan (When to use):** All-pairs shortest path problems; dense graphs; graphs with negative weights (but no negative cycles).

---

## Array Implementation

**Question:** How would you implement or utilize `Floyd_Warshall` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

const int INF = 1e9;

// Array representation usually means Adjacency Matrix
void run_Floyd_Warshall_Array() {
    int V = 4;
    vector<vector<int>> dist = {
        {0, 5, INF, 10},
        {INF, 0, 3, INF},
        {INF, INF, 0, 1},
        {INF, INF, INF, 0}
    };
    
    for (int k = 0; k < V; k++) {
        for (int i = 0; i < V; i++) {
            for (int j = 0; j < V; j++) {
                if (dist[i][k] < INF && dist[k][j] < INF)
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]);
            }
        }
    }
    
    cout << "Floyd-Warshall Array (Adjacency Matrix):" << endl;
    for (int i = 0; i < V; i++) {
        for (int j = 0; j < V; j++) {
            if (dist[i][j] == INF) cout << "INF ";
            else cout << dist[i][j] << " ";
        }
        cout << endl;
    }
}

int main() {
    run_Floyd_Warshall_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Floyd_Warshall` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <vector>
#include <algorithm>

using namespace std;

const int INF = 1e9;

void run_Floyd_Warshall_LinkedList() {
    int V = 4;
    vector<list<pair<int, int>>> adj(V);
    
    adj[0].push_back({1, 5});
    adj[0].push_back({3, 10});
    adj[1].push_back({2, 3});
    adj[2].push_back({3, 1});
    
    vector<vector<int>> dist(V, vector<int>(V, INF));
    for (int i = 0; i < V; i++) dist[i][i] = 0;
    
    for (int u = 0; u < V; u++) {
        for (auto& edge : adj[u]) {
            dist[u][edge.first] = edge.second;
        }
    }
    
    for (int k = 0; k < V; k++) {
        for (int i = 0; i < V; i++) {
            for (int j = 0; j < V; j++) {
                if (dist[i][k] < INF && dist[k][j] < INF)
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]);
            }
        }
    }
    
    cout << "Floyd-Warshall Linked List (Adjacency List):" << endl;
    for (int i = 0; i < V; i++) {
        for (int j = 0; j < V; j++) {
            if (dist[i][j] == INF) cout << "INF ";
            else cout << dist[i][j] << "   ";
        }
        cout << endl;
    }
}
```

## Tree Implementation

**Question:** Demonstrate `Floyd_Warshall` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

const int INF = 1e9;

struct TreeNode {
    int val;
    vector<pair<TreeNode*, int>> children;
    TreeNode(int x) : val(x) {}
};

// DFS to populate adjacency matrix for FW
void populateDist(TreeNode* node, vector<vector<int>>& dist, int parent_val) {
    if (!node) return;
    dist[node->val][node->val] = 0;
    for (auto& edge : node->children) {
        dist[node->val][edge.first->val] = edge.second;
        dist[edge.first->val][node->val] = edge.second; // assuming undirected tree
        populateDist(edge.first, dist, node->val);
    }
}

void run_Floyd_Warshall_Tree() {
    TreeNode* root = new TreeNode(0);
    root->children.push_back({new TreeNode(1), 5});
    root->children.push_back({new TreeNode(2), 10});
    root->children[0].first->children.push_back({new TreeNode(3), 2});
    
    int V = 4;
    vector<vector<int>> dist(V, vector<int>(V, INF));
    populateDist(root, dist, -1);
    
    for (int k = 0; k < V; k++) {
        for (int i = 0; i < V; i++) {
            for (int j = 0; j < V; j++) {
                if (dist[i][k] < INF && dist[k][j] < INF)
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]);
            }
        }
    }
    
    cout << "Floyd-Warshall Tree:" << endl;
    for (int i = 0; i < V; i++) {
        for (int j = 0; j < V; j++) {
            cout << dist[i][j] << " ";
        }
        cout << endl;
    }
}
```
"""

fw_c = """# Floyd Warshall

## Definition
**What it does:** Finds all-pairs shortest paths in a directed weighted graph.

## Identification (Pehchan)
**When to use it / Signature Trait:** All-pairs shortest path problems; dense graphs; graphs with negative weights (but no negative cycles).

---

## Information
`Floyd_Warshall` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Floyd_Warshall` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>

#define V 4
#define INF 99999

void printSolution(int dist[][V]) {
    printf("Floyd-Warshall Array (Adjacency Matrix):\\n");
    for (int i = 0; i < V; i++) {
        for (int j = 0; j < V; j++) {
            if (dist[i][j] == INF)
                printf("%7s", "INF");
            else
                printf("%7d", dist[i][j]);
        }
        printf("\\n");
    }
}

void floyd_warshall_array(int graph[][V]) {
    int dist[V][V], i, j, k;

    for (i = 0; i < V; i++)
        for (j = 0; j < V; j++)
            dist[i][j] = graph[i][j];

    for (k = 0; k < V; k++) {
        for (i = 0; i < V; i++) {
            for (j = 0; j < V; j++) {
                if (dist[i][k] + dist[k][j] < dist[i][j])
                    dist[i][j] = dist[i][k] + dist[k][j];
            }
        }
    }

    printSolution(dist);
}

int main() {
    int graph[V][V] = { {0,   5,  INF, 10},
                        {INF, 0,   3, INF},
                        {INF, INF, 0,   1},
                        {INF, INF, INF, 0} };
    floyd_warshall_array(graph);
    return 0;
}
```

### Linked List Implementation
```c
#include <stdio.h>
#include <stdlib.h>

#define V 4
#define INF 99999

struct AdjListNode {
    int dest;
    int weight;
    struct AdjListNode* next;
};

struct AdjList {
    struct AdjListNode *head;
};

struct Graph {
    int numVertices;
    struct AdjList* array;
};

struct AdjListNode* newAdjListNode(int dest, int weight) {
    struct AdjListNode* newNode = (struct AdjListNode*)malloc(sizeof(struct AdjListNode));
    newNode->dest = dest;
    newNode->weight = weight;
    newNode->next = NULL;
    return newNode;
}

struct Graph* createGraph(int vertices) {
    struct Graph* graph = (struct Graph*)malloc(sizeof(struct Graph));
    graph->numVertices = vertices;
    graph->array = (struct AdjList*)malloc(vertices * sizeof(struct AdjList));
    for (int i = 0; i < vertices; ++i)
        graph->array[i].head = NULL;
    return graph;
}

void addEdge(struct Graph* graph, int src, int dest, int weight) {
    struct AdjListNode* newNode = newAdjListNode(dest, weight);
    newNode->next = graph->array[src].head;
    graph->array[src].head = newNode;
}

void floyd_warshall_linked_list(struct Graph* graph) {
    int dist[V][V], i, j, k;

    for (i = 0; i < V; i++)
        for (j = 0; j < V; j++) {
            if (i == j) dist[i][j] = 0;
            else dist[i][j] = INF;
        }

    for (i = 0; i < V; i++) {
        struct AdjListNode* pCrawl = graph->array[i].head;
        while (pCrawl != NULL) {
            dist[i][pCrawl->dest] = pCrawl->weight;
            pCrawl = pCrawl->next;
        }
    }

    for (k = 0; k < V; k++) {
        for (i = 0; i < V; i++) {
            for (j = 0; j < V; j++) {
                if (dist[i][k] + dist[k][j] < dist[i][j])
                    dist[i][j] = dist[i][k] + dist[k][j];
            }
        }
    }

    printf("Floyd-Warshall Linked List (Adjacency List):\\n");
    for (i = 0; i < V; i++) {
        for (j = 0; j < V; j++) {
            if (dist[i][j] == INF) printf("%7s", "INF");
            else printf("%7d", dist[i][j]);
        }
        printf("\\n");
    }
}
```

### Tree Implementation
```c
#include <stdio.h>
#include <stdlib.h>

#define V 4
#define INF 99999

struct TreeNode {
    int id;
    int weight; // edge from parent
    struct TreeNode* left;
    struct TreeNode* right;
};

struct TreeNode* newNode(int id, int weight) {
    struct TreeNode* node = (struct TreeNode*)malloc(sizeof(struct TreeNode));
    node->id = id;
    node->weight = weight;
    node->left = NULL;
    node->right = NULL;
    return node;
}

void traverse(struct TreeNode* node, int dist[][V], int parent_id) {
    if (node == NULL) return;
    dist[node->id][node->id] = 0;
    if (parent_id != -1) {
        dist[parent_id][node->id] = node->weight;
        dist[node->id][parent_id] = node->weight; // undirected tree
    }
    traverse(node->left, dist, node->id);
    traverse(node->right, dist, node->id);
}

void floyd_warshall_tree(struct TreeNode* root) {
    int dist[V][V], i, j, k;

    for (i = 0; i < V; i++)
        for (j = 0; j < V; j++) {
            if (i == j) dist[i][j] = 0;
            else dist[i][j] = INF;
        }

    traverse(root, dist, -1);

    for (k = 0; k < V; k++) {
        for (i = 0; i < V; i++) {
            for (j = 0; j < V; j++) {
                if (dist[i][k] + dist[k][j] < dist[i][j])
                    dist[i][j] = dist[i][k] + dist[k][j];
            }
        }
    }

    printf("Floyd-Warshall Tree:\\n");
    for (i = 0; i < V; i++) {
        for (j = 0; j < V; j++) {
            if (dist[i][j] == INF) printf("%7s", "INF");
            else printf("%7d", dist[i][j]);
        }
        printf("\\n");
    }
}
```

## Complexity
- **Time Complexity:** O(V^3)
- **Space Complexity:** O(V^2)

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.
- Can be highly efficient when paired with the right data structure.

### Negatives:
- Can suffer from performance degradation if used on an incompatible data structure.
- Some advanced algorithms have a steep learning curve or high space overhead.
"""

with open('Floyd_Warshall_ad/Floyd_Warshall_CPP.md', 'w') as f:
    f.write(fw_cpp)
    
with open('Floyd_Warshall_ad/Floyd_Warshall_C.md', 'w') as f:
    f.write(fw_c)
