# Topological Sort in C++

## Definition & Identification
- **Definition:** Linearly orders vertices of a Directed Acyclic Graph (DAG) based on dependencies.
- **Pehchan (When to use):** Task scheduling; course prerequisites; dependency resolution.

---

## Array Implementation

**Question:** How would you implement or utilize `Topological Sort` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <queue>

using namespace std;

// Array implementation assuming Adjacency Matrix
void run_Topological_Sort_Array() {
    int V = 5;
    // Adjacency Matrix for a DAG
    vector<vector<int>> adj = {
        {0, 1, 0, 0, 0},
        {0, 0, 1, 0, 0},
        {0, 0, 0, 1, 1},
        {0, 0, 0, 0, 0},
        {0, 0, 0, 1, 0}
    };
    
    vector<int> inDegree(V, 0);
    for (int i = 0; i < V; ++i) {
        for (int j = 0; j < V; ++j) {
            if (adj[i][j]) {
                inDegree[j]++;
            }
        }
    }
    
    queue<int> q;
    for (int i = 0; i < V; ++i) {
        if (inDegree[i] == 0) q.push(i);
    }
    
    vector<int> topoOrder;
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        topoOrder.push_back(u);
        
        for (int v = 0; v < V; ++v) {
            if (adj[u][v]) {
                inDegree[v]--;
                if (inDegree[v] == 0) {
                    q.push(v);
                }
            }
        }
    }
    
    cout << "Topological Sort (Adjacency Matrix): ";
    for (int node : topoOrder) cout << node << " ";
    cout << endl;
}

int main() {
    run_Topological_Sort_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Topological Sort` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <list>
#include <queue>

using namespace std;

// Linked List implementation assuming Adjacency List
void run_Topological_Sort_LinkedList() {
    int V = 5;
    // Adjacency List for a DAG
    vector<list<int>> adj(V);
    adj[0].push_back(1);
    adj[1].push_back(2);
    adj[2].push_back(3);
    adj[2].push_back(4);
    adj[4].push_back(3);
    
    vector<int> inDegree(V, 0);
    for (int i = 0; i < V; ++i) {
        for (int v : adj[i]) {
            inDegree[v]++;
        }
    }
    
    queue<int> q;
    for (int i = 0; i < V; ++i) {
        if (inDegree[i] == 0) q.push(i);
    }
    
    vector<int> topoOrder;
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        topoOrder.push_back(u);
        
        for (int v : adj[u]) {
            inDegree[v]--;
            if (inDegree[v] == 0) {
                q.push(v);
            }
        }
    }
    
    cout << "Topological Sort (Adjacency List): ";
    for (int node : topoOrder) cout << node << " ";
    cout << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Topological Sort` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>

using namespace std;

struct TreeNode {
    int data;
    TreeNode *left, *right;
    TreeNode(int val) : data(val), left(nullptr), right(nullptr) {}
};

// Topological Sort on a directed tree (root to leaves) is equivalent to Pre-order traversal
void run_Topological_Sort_Tree(TreeNode* root) {
    if (!root) return;
    cout << root->data << " ";
    run_Topological_Sort_Tree(root->left);
    run_Topological_Sort_Tree(root->right);
}
```
