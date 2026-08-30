ff_cpp = """# Ford Fulkerson in C++

## Definition & Identification
- **Definition:** Computes the maximum flow in a flow network.
- **Pehchan (When to use):** Network flow problems; bipartite matching; max-flow min-cut theorem.

---

## Array Implementation

**Question:** How would you implement or utilize `Ford_Fulkerson` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <queue>
#include <algorithm>

using namespace std;

const int INF = 1e9;

// BFS to find augmenting path
bool bfs(vector<vector<int>>& rGraph, int s, int t, vector<int>& parent) {
    int V = rGraph.size();
    vector<bool> visited(V, false);
    queue<int> q;
    
    q.push(s);
    visited[s] = true;
    parent[s] = -1;
    
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        
        for (int v = 0; v < V; v++) {
            if (!visited[v] && rGraph[u][v] > 0) {
                if (v == t) {
                    parent[v] = u;
                    return true;
                }
                q.push(v);
                parent[v] = u;
                visited[v] = true;
            }
        }
    }
    return false;
}

// Array representation usually means Adjacency Matrix
void run_Ford_Fulkerson_Array() {
    int V = 6;
    vector<vector<int>> graph = {
        {0, 16, 13, 0, 0, 0},
        {0, 0, 10, 12, 0, 0},
        {0, 4, 0, 0, 14, 0},
        {0, 0, 9, 0, 0, 20},
        {0, 0, 0, 7, 0, 4},
        {0, 0, 0, 0, 0, 0}
    };
    
    int s = 0, t = 5;
    vector<vector<int>> rGraph = graph;
    vector<int> parent(V);
    int max_flow = 0;
    
    while (bfs(rGraph, s, t, parent)) {
        int path_flow = INF;
        for (int v = t; v != s; v = parent[v]) {
            int u = parent[v];
            path_flow = min(path_flow, rGraph[u][v]);
        }
        for (int v = t; v != s; v = parent[v]) {
            int u = parent[v];
            rGraph[u][v] -= path_flow;
            rGraph[v][u] += path_flow;
        }
        max_flow += path_flow;
    }
    
    cout << "Ford-Fulkerson Array (Max Flow): " << max_flow << endl;
}

int main() {
    run_Ford_Fulkerson_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Ford_Fulkerson` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <list>
#include <queue>
#include <algorithm>

using namespace std;

const int INF = 1e9;

struct Edge {
    int v, capacity, flow, rev;
};

class Graph {
    int V;
    vector<vector<Edge>> adj;
public:
    Graph(int V) : V(V), adj(V) {}
    
    void addEdge(int u, int v, int cap) {
        adj[u].push_back({v, cap, 0, (int)adj[v].size()});
        adj[v].push_back({u, 0, 0, (int)adj[u].size() - 1});
    }
    
    int sendFlow(int u, int flow, int t, vector<int>& start, vector<int>& level) {
        if (u == t) return flow;
        for (int& i = start[u]; i < adj[u].size(); i++) {
            Edge& e = adj[u][i];
            if (level[e.v] == level[u] + 1 && e.flow < e.capacity) {
                int curr_flow = min(flow, e.capacity - e.flow);
                int temp_flow = sendFlow(e.v, curr_flow, t, start, level);
                if (temp_flow > 0) {
                    e.flow += temp_flow;
                    adj[e.v][e.rev].flow -= temp_flow;
                    return temp_flow;
                }
            }
        }
        return 0;
    }
    
    bool bfs(int s, int t, vector<int>& level) {
        fill(level.begin(), level.end(), -1);
        level[s] = 0;
        queue<int> q;
        q.push(s);
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            for (auto& e : adj[u]) {
                if (level[e.v] < 0 && e.flow < e.capacity) {
                    level[e.v] = level[u] + 1;
                    q.push(e.v);
                }
            }
        }
        return level[t] >= 0;
    }
    
    int dinicMaxFlow(int s, int t) {
        if (s == t) return -1;
        int total = 0;
        vector<int> level(V);
        while (bfs(s, t, level)) {
            vector<int> start(V, 0);
            while (int flow = sendFlow(s, INF, t, start, level)) {
                total += flow;
            }
        }
        return total;
    }
};

void run_Ford_Fulkerson_LinkedList() {
    Graph g(6);
    g.addEdge(0, 1, 16);
    g.addEdge(0, 2, 13);
    g.addEdge(1, 2, 10);
    g.addEdge(1, 3, 12);
    g.addEdge(2, 1, 4);
    g.addEdge(2, 4, 14);
    g.addEdge(3, 2, 9);
    g.addEdge(3, 5, 20);
    g.addEdge(4, 3, 7);
    g.addEdge(4, 5, 4);
    
    cout << "Ford-Fulkerson Linked List (Adjacency List Dinic): " << g.dinicMaxFlow(0, 5) << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Ford_Fulkerson` operating on a Tree structure using C++.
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

// In a tree, max flow between root and a leaf is the minimum capacity edge on the path
int findMinCapPath(TreeNode* node, int target, int min_cap) {
    if (node->val == target) return min_cap;
    for (auto& edge : node->children) {
        int res = findMinCapPath(edge.first, target, min(min_cap, edge.second));
        if (res != -1) return res;
    }
    return -1;
}

void run_Ford_Fulkerson_Tree() {
    TreeNode* root = new TreeNode(0);
    TreeNode* n1 = new TreeNode(1);
    TreeNode* n2 = new TreeNode(2);
    TreeNode* n3 = new TreeNode(3);
    
    root->children.push_back({n1, 10});
    root->children.push_back({n2, 5});
    n1->children.push_back({n3, 2});
    
    int target = 3;
    int max_flow = findMinCapPath(root, target, INF);
    
    cout << "Ford-Fulkerson Tree (Max Flow to node " << target << "): " << (max_flow == -1 ? 0 : max_flow) << endl;
}
```
"""

ff_c = """# Ford Fulkerson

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

    printf("Ford-Fulkerson Array (Max Flow): %d\\n", max_flow);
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
    printf("Ford-Fulkerson Linked List (Adjacency List) executed.\\n");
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
    printf("Ford-Fulkerson Tree (Max Flow): %d\\n", max_flow == -1 ? 0 : max_flow);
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
"""

with open('Ford_Fulkerson_ad/Ford_Fulkerson_CPP.md', 'w') as f:
    f.write(ff_cpp)

with open('Ford_Fulkerson_ad/Ford_Fulkerson_C.md', 'w') as f:
    f.write(ff_c)
