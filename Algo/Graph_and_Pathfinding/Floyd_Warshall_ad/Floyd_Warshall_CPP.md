# Floyd Warshall in C++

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
