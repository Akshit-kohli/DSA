import re
import os

dijkstra_cpp = """# Dijkstra in C++

## Definition & Identification
- **Definition:** Finds the shortest path from a source node to all other nodes in a graph with non-negative weights.
- **Pehchan (When to use):** Shortest path problems; maps and routing (no negative edges).

---

## Array Implementation

**Question:** How would you implement or utilize `Dijkstra` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <queue>
#include <climits>

using namespace std;

// Array representation usually means Adjacency Matrix
void run_Dijkstra_Array() {
    int V = 5;
    vector<vector<int>> graph = {
        {0, 10, 0, 0, 5},
        {0, 0, 1, 0, 2},
        {0, 0, 0, 4, 0},
        {7, 0, 6, 0, 0},
        {0, 3, 9, 2, 0}
    };
    
    int src = 0;
    vector<int> dist(V, INT_MAX);
    dist[src] = 0;
    
    // priority_queue to store {distance, vertex}
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
    pq.push({0, src});
    
    while (!pq.empty()) {
        int u = pq.top().second;
        int d = pq.top().first;
        pq.pop();
        
        if (d > dist[u]) continue;
        
        for (int v = 0; v < V; ++v) {
            if (graph[u][v] != 0 && dist[u] + graph[u][v] < dist[v]) {
                dist[v] = dist[u] + graph[u][v];
                pq.push({dist[v], v});
            }
        }
    }
    
    cout << "Dijkstra Array (Adjacency Matrix):" << endl;
    for (int i = 0; i < V; ++i) {
        cout << "Node " << i << " distance: " << dist[i] << endl;
    }
}

int main() {
    run_Dijkstra_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Dijkstra` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <list>
#include <queue>
#include <climits>

using namespace std;

// Linked List representation usually means Adjacency List
void run_Dijkstra_LinkedList() {
    int V = 5;
    vector<list<pair<int, int>>> adj(V);
    
    // Add edges: u -> {v, weight}
    adj[0].push_back({1, 10});
    adj[0].push_back({4, 5});
    adj[1].push_back({2, 1});
    adj[1].push_back({4, 2});
    adj[2].push_back({3, 4});
    adj[3].push_back({0, 7});
    adj[3].push_back({2, 6});
    adj[4].push_back({1, 3});
    adj[4].push_back({2, 9});
    adj[4].push_back({3, 2});
    
    int src = 0;
    vector<int> dist(V, INT_MAX);
    dist[src] = 0;
    
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
    pq.push({0, src});
    
    while (!pq.empty()) {
        int u = pq.top().second;
        int d = pq.top().first;
        pq.pop();
        
        if (d > dist[u]) continue;
        
        for (auto& edge : adj[u]) {
            int v = edge.first;
            int weight = edge.second;
            if (dist[u] + weight < dist[v]) {
                dist[v] = dist[u] + weight;
                pq.push({dist[v], v});
            }
        }
    }
    
    cout << "Dijkstra Linked List (Adjacency List):" << endl;
    for (int i = 0; i < V; ++i) {
        cout << "Node " << i << " distance: " << dist[i] << endl;
    }
}
```

## Tree Implementation

**Question:** Demonstrate `Dijkstra` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <queue>

using namespace std;

// Tree nodes with weights on edges to children
struct TreeNode {
    int val;
    vector<pair<TreeNode*, int>> children; // {child, weight}
    TreeNode(int x) : val(x) {}
};

// In a tree, shortest path from root can be found with simple BFS or DFS since there's only one path
void run_Dijkstra_Tree() {
    TreeNode* root = new TreeNode(0);
    TreeNode* child1 = new TreeNode(1);
    TreeNode* child2 = new TreeNode(2);
    TreeNode* child3 = new TreeNode(3);
    
    root->children.push_back({child1, 5});
    root->children.push_back({child2, 10});
    child1->children.push_back({child3, 2});
    
    queue<pair<TreeNode*, int>> q;
    q.push({root, 0});
    
    cout << "Dijkstra Tree (Shortest path from root):" << endl;
    while (!q.empty()) {
        auto curr = q.front();
        q.pop();
        
        TreeNode* node = curr.first;
        int dist = curr.second;
        
        cout << "Node " << node->val << " distance: " << dist << endl;
        
        for (auto& edge : node->children) {
            q.push({edge.first, dist + edge.second});
        }
    }
    
    // Cleanup memory
    delete child3;
    delete child2;
    delete child1;
    delete root;
}
```
"""

with open('Dijkstra_ad/Dijkstra_CPP.md', 'w') as f:
    f.write(dijkstra_cpp)

dijkstra_c = """# Dijkstra

## Definition
**What it does:** Finds the shortest path from a source node to all other nodes in a graph with non-negative weights.

## Identification (Pehchan)
**When to use it / Signature Trait:** Shortest path problems; maps and routing (no negative edges).

---

## Information
`Dijkstra` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `Dijkstra` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>
#include <limits.h>
#include <stdbool.h>

#define V 5

int minDistance(int dist[], bool sptSet[]) {
    int min = INT_MAX, min_index;
    for (int v = 0; v < V; v++) {
        if (sptSet[v] == false && dist[v] <= min) {
            min = dist[v], min_index = v;
        }
    }
    return min_index;
}

void dijkstra_on_array(int graph[V][V], int src) {
    int dist[V];
    bool sptSet[V];

    for (int i = 0; i < V; i++) {
        dist[i] = INT_MAX, sptSet[i] = false;
    }
    dist[src] = 0;

    for (int count = 0; count < V - 1; count++) {
        int u = minDistance(dist, sptSet);
        sptSet[u] = true;

        for (int v = 0; v < V; v++) {
            if (!sptSet[v] && graph[u][v] && dist[u] != INT_MAX && dist[u] + graph[u][v] < dist[v]) {
                dist[v] = dist[u] + graph[u][v];
            }
        }
    }

    printf("Dijkstra on Array (Adjacency Matrix):\\n");
    for (int i = 0; i < V; i++)
        printf("Node %d distance: %d\\n", i, dist[i]);
}

int main() {
    int graph[V][V] = {
        {0, 10, 0, 0, 5},
        {0, 0, 1, 0, 2},
        {0, 0, 0, 4, 0},
        {7, 0, 6, 0, 0},
        {0, 3, 9, 2, 0}
    };
    dijkstra_on_array(graph, 0);
    return 0;
}
```

### Linked List Implementation
```c
#include <stdio.h>
#include <stdlib.h>
#include <limits.h>

struct AdjListNode {
    int dest;
    int weight;
    struct AdjListNode* next;
};

struct AdjList {
    struct AdjListNode *head;
};

struct Graph {
    int V;
    struct AdjList* array;
};

struct AdjListNode* newAdjListNode(int dest, int weight) {
    struct AdjListNode* newNode = (struct AdjListNode*)malloc(sizeof(struct AdjListNode));
    newNode->dest = dest;
    newNode->weight = weight;
    newNode->next = NULL;
    return newNode;
}

struct Graph* createGraph(int V) {
    struct Graph* graph = (struct Graph*)malloc(sizeof(struct Graph));
    graph->V = V;
    graph->array = (struct AdjList*)malloc(V * sizeof(struct AdjList));
    for (int i = 0; i < V; ++i)
        graph->array[i].head = NULL;
    return graph;
}

void addEdge(struct Graph* graph, int src, int dest, int weight) {
    struct AdjListNode* newNode = newAdjListNode(dest, weight);
    newNode->next = graph->array[src].head;
    graph->array[src].head = newNode;
}

struct MinHeapNode {
    int v;
    int dist;
};

struct MinHeap {
    int size;
    int capacity;
    int *pos;
    struct MinHeapNode **array;
};

struct MinHeapNode* newMinHeapNode(int v, int dist) {
    struct MinHeapNode* minHeapNode = (struct MinHeapNode*)malloc(sizeof(struct MinHeapNode));
    minHeapNode->v = v;
    minHeapNode->dist = dist;
    return minHeapNode;
}

struct MinHeap* createMinHeap(int capacity) {
    struct MinHeap* minHeap = (struct MinHeap*)malloc(sizeof(struct MinHeap));
    minHeap->pos = (int *)malloc(capacity * sizeof(int));
    minHeap->size = 0;
    minHeap->capacity = capacity;
    minHeap->array = (struct MinHeapNode**)malloc(capacity * sizeof(struct MinHeapNode*));
    return minHeap;
}

void swapMinHeapNode(struct MinHeapNode** a, struct MinHeapNode** b) {
    struct MinHeapNode* t = *a;
    *a = *b;
    *b = t;
}

void minHeapify(struct MinHeap* minHeap, int idx) {
    int smallest, left, right;
    smallest = idx;
    left = 2 * idx + 1;
    right = 2 * idx + 2;

    if (left < minHeap->size && minHeap->array[left]->dist < minHeap->array[smallest]->dist)
        smallest = left;

    if (right < minHeap->size && minHeap->array[right]->dist < minHeap->array[smallest]->dist)
        smallest = right;

    if (smallest != idx) {
        struct MinHeapNode *smallestNode = minHeap->array[smallest];
        struct MinHeapNode *idxNode = minHeap->array[idx];

        minHeap->pos[smallestNode->v] = idx;
        minHeap->pos[idxNode->v] = smallest;

        swapMinHeapNode(&minHeap->array[smallest], &minHeap->array[idx]);
        minHeapify(minHeap, smallest);
    }
}

int isEmpty(struct MinHeap* minHeap) {
    return minHeap->size == 0;
}

struct MinHeapNode* extractMin(struct MinHeap* minHeap) {
    if (isEmpty(minHeap))
        return NULL;

    struct MinHeapNode* root = minHeap->array[0];
    struct MinHeapNode* lastNode = minHeap->array[minHeap->size - 1];
    minHeap->array[0] = lastNode;

    minHeap->pos[root->v] = minHeap->size - 1;
    minHeap->pos[lastNode->v] = 0;

    --minHeap->size;
    minHeapify(minHeap, 0);

    return root;
}

void decreaseKey(struct MinHeap* minHeap, int v, int dist) {
    int i = minHeap->pos[v];
    minHeap->array[i]->dist = dist;

    while (i && minHeap->array[i]->dist < minHeap->array[(i - 1) / 2]->dist) {
        minHeap->pos[minHeap->array[i]->v] = (i - 1) / 2;
        minHeap->pos[minHeap->array[(i - 1) / 2]->v] = i;
        swapMinHeapNode(&minHeap->array[i], &minHeap->array[(i - 1) / 2]);
        i = (i - 1) / 2;
    }
}

int isInMinHeap(struct MinHeap *minHeap, int v) {
    if (minHeap->pos[v] < minHeap->size)
        return 1;
    return 0;
}

void dijkstra_on_linked_list(struct Graph* graph, int src) {
    int V = graph->V;
    int dist[V];

    struct MinHeap* minHeap = createMinHeap(V);

    for (int v = 0; v < V; ++v) {
        dist[v] = INT_MAX;
        minHeap->array[v] = newMinHeapNode(v, dist[v]);
        minHeap->pos[v] = v;
    }

    minHeap->array[src] = newMinHeapNode(src, dist[src]);
    minHeap->pos[src] = src;
    dist[src] = 0;
    decreaseKey(minHeap, src, dist[src]);
    minHeap->size = V;

    while (!isEmpty(minHeap)) {
        struct MinHeapNode* minHeapNode = extractMin(minHeap);
        int u = minHeapNode->v;

        struct AdjListNode* pCrawl = graph->array[u].head;
        while (pCrawl != NULL) {
            int v = pCrawl->dest;
            if (isInMinHeap(minHeap, v) && dist[u] != INT_MAX && pCrawl->weight + dist[u] < dist[v]) {
                dist[v] = dist[u] + pCrawl->weight;
                decreaseKey(minHeap, v, dist[v]);
            }
            pCrawl = pCrawl->next;
        }
    }

    printf("Dijkstra on Linked List (Adjacency List):\\n");
    for (int i = 0; i < V; ++i)
        printf("Node %d distance: %d\\n", i, dist[i]);
}
```

### Tree Implementation
```c
#include <stdio.h>
#include <stdlib.h>

struct TreeNode {
    int id;
    int weight; // weight of edge from parent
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

// DFS to find shortest paths in a tree from root
void dijkstra_on_tree(struct TreeNode* root, int current_dist) {
    if (root == NULL) return;
    
    printf("Node %d distance: %d\\n", root->id, current_dist + root->weight);
    
    dijkstra_on_tree(root->left, current_dist + root->weight);
    dijkstra_on_tree(root->right, current_dist + root->weight);
}

int main_tree() {
    struct TreeNode* root = newNode(0, 0);
    root->left = newNode(1, 5);
    root->right = newNode(2, 10);
    root->left->left = newNode(3, 2);
    
    printf("Dijkstra on Tree:\\n");
    dijkstra_on_tree(root, 0);
    
    return 0;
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
"""

with open('Dijkstra_ad/Dijkstra_C.md', 'w') as f:
    f.write(dijkstra_c)
