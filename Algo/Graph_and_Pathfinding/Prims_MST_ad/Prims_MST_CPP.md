# Prims MST in C++

## Definition & Identification
- **Definition:** Builds a Minimum Spanning Tree by adding the cheapest edge from the tree to a new node.
- **Pehchan (When to use):** Dense graphs; finding the cheapest way to connect all nodes.

---

## Array Implementation (Adjacency Matrix)

**Question:** How would you implement `Prims MST` on an Array (Adjacency Matrix) using C++?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <climits>

using namespace std;

// Time Complexity: O(V^2)
void prims_mst_matrix(const vector<vector<int>>& graph, int V) {
    vector<int> parent(V, -1);
    vector<int> key(V, INT_MAX);
    vector<bool> mstSet(V, false);

    key[0] = 0;

    for (int count = 0; count < V - 1; count++) {
        int u = -1;
        int minKey = INT_MAX;
        for (int v = 0; v < V; v++) {
            if (!mstSet[v] && key[v] < minKey) {
                minKey = key[v];
                u = v;
            }
        }
        
        if (u == -1) break;
        mstSet[u] = true;

        for (int v = 0; v < V; v++) {
            if (graph[u][v] && !mstSet[v] && graph[u][v] < key[v]) {
                parent[v] = u;
                key[v] = graph[u][v];
            }
        }
    }

    cout << "Edge \tWeight\n";
    for (int i = 1; i < V; i++)
        if (parent[i] != -1)
            cout << parent[i] << " - " << i << " \t" << graph[i][parent[i]] << " \n";
}

int main() {
    int V = 5;
    vector<vector<int>> graph = {
        { 0, 2, 0, 6, 0 },
        { 2, 0, 3, 8, 5 },
        { 0, 3, 0, 0, 7 },
        { 6, 8, 0, 0, 9 },
        { 0, 5, 7, 9, 0 }
    };

    cout << "Prim's MST (Adjacency Matrix):\n";
    prims_mst_matrix(graph, V);
    return 0;
}
```

## Linked List Implementation (Adjacency List)

**Question:** How can `Prims MST` be adapted for a Linked List (Adjacency List) data structure using C++ STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <queue>
#include <climits>

using namespace std;

typedef pair<int, int> pii;

// Time Complexity: O(E log V)
void prims_mst_adj_list(const vector<vector<pii>>& adj, int V) {
    priority_queue<pii, vector<pii>, greater<pii>> pq;
    vector<int> key(V, INT_MAX);
    vector<int> parent(V, -1);
    vector<bool> inMST(V, false);

    pq.push({0, 0});
    key[0] = 0;

    while (!pq.empty()) {
        int u = pq.top().second;
        pq.pop();
        
        if (inMST[u]) continue;
        inMST[u] = true;

        for (auto& edge : adj[u]) {
            int v = edge.first;
            int weight = edge.second;

            if (!inMST[v] && key[v] > weight) {
                key[v] = weight;
                pq.push({key[v], v});
                parent[v] = u;
            }
        }
    }

    cout << "Edge \tWeight\n";
    for (int i = 1; i < V; ++i)
        if (parent[i] != -1)
            cout << parent[i] << " - " << i << " \t" << key[i] << "\n";
}

int main() {
    int V = 5;
    vector<vector<pii>> adj(V);

    adj[0].push_back({1, 2});
    adj[0].push_back({3, 6});
    adj[1].push_back({0, 2});
    adj[1].push_back({2, 3});
    adj[1].push_back({3, 8});
    adj[1].push_back({4, 5});
    adj[2].push_back({1, 3});
    adj[2].push_back({4, 7});
    adj[3].push_back({0, 6});
    adj[3].push_back({1, 8});
    adj[3].push_back({4, 9});
    adj[4].push_back({1, 5});
    adj[4].push_back({2, 7});
    adj[4].push_back({3, 9});

    cout << "Prim's MST (Adjacency List):\n";
    prims_mst_adj_list(adj, V);

    return 0;
}
```

## Tree Implementation

**Note:** Minimum Spanning Tree algorithms are run on graphs to produce a Tree (specifically, a minimum spanning tree). If the data structure is already a tree, it is its own MST, and no further edges need to be removed or added.
