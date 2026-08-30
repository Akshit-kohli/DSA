# Bellman Ford in C++

## Definition & Identification
- **Definition:** Finds the shortest path from a source node to all others, handling negative edge weights.
- **Pehchan (When to use):** Graphs with negative weights; detecting negative weight cycles.

---

## Array Implementation

**Question:** How would you implement or utilize `Bellman Ford` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>

using namespace std;

void run_Bellman_Ford_Array() {
    int V = 4;
    vector<vector<int>> adj = {
        {0, 4, 0, 5},
        {0, 0, 0, 0},
        {0, -10, 0, 0},
        {0, 0, 3, 0}
    };
    
    vector<int> dist(V, 1e9);
    dist[0] = 0;
    
    for (int i = 0; i < V - 1; i++) {
        for (int u = 0; u < V; u++) {
            for (int v = 0; v < V; v++) {
                if (adj[u][v] != 0 && dist[u] != 1e9 && dist[u] + adj[u][v] < dist[v]) {
                    dist[v] = dist[u] + adj[u][v];
                }
            }
        }
    }
    
    cout << "Bellman Ford (Adjacency Matrix) Distances: ";
    for (int i = 0; i < V; i++) cout << dist[i] << " ";
    cout << endl;
}

int main() {
    run_Bellman_Ford_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Bellman Ford` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <list>

using namespace std;

struct Edge {
    int to, weight;
};

void run_Bellman_Ford_LinkedList() {
    int V = 4;
    vector<list<Edge>> adj(V);
    adj[0].push_back({1, 4});
    adj[0].push_back({3, 5});
    adj[3].push_back({2, 3});
    adj[2].push_back({1, -10});
    
    vector<int> dist(V, 1e9);
    dist[0] = 0;
    
    for (int i = 0; i < V - 1; i++) {
        for (int u = 0; u < V; u++) {
            for (auto& edge : adj[u]) {
                if (dist[u] != 1e9 && dist[u] + edge.weight < dist[edge.to]) {
                    dist[edge.to] = dist[u] + edge.weight;
                }
            }
        }
    }
    
    cout << "Bellman Ford (Adjacency List) Distances: ";
    for (int i = 0; i < V; i++) cout << dist[i] << " ";
    cout << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Bellman Ford` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <vector>

using namespace std;

struct TreeNode {
    int id;
    vector<pair<TreeNode*, int>> children;
    TreeNode(int i) : id(i) {}
};

void getEdges(TreeNode* node, vector<pair<int, pair<int, int>>>& edges) {
    if (!node) return;
    for (auto& child : node->children) {
        edges.push_back({node->id, {child.first->id, child.second}});
        getEdges(child.first, edges);
    }
}

void run_Bellman_Ford_Tree() {
    TreeNode* root = new TreeNode(0);
    TreeNode* child1 = new TreeNode(1);
    TreeNode* child2 = new TreeNode(2);
    root->children.push_back({child1, 10});
    root->children.push_back({child2, 5});
    child2->children.push_back({new TreeNode(3), -2});
    
    vector<pair<int, pair<int, int>>> edges;
    getEdges(root, edges);
    
    int V = 4;
    vector<int> dist(V, 1e9);
    dist[0] = 0; 
    
    for (int i = 0; i < V - 1; i++) {
        for (auto& e : edges) {
            int u = e.first, v = e.second.first, w = e.second.second;
            if (dist[u] != 1e9 && dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;
            }
        }
    }
    
    cout << "Bellman Ford (Tree) Distances: ";
    for (int i = 0; i < V; i++) cout << dist[i] << " ";
    cout << endl;
}
```
