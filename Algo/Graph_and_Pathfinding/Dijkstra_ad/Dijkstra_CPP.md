# Dijkstra in C++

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
