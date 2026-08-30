# DFS in C++

## Definition & Identification
- **Definition:** Explores a graph by going as deep as possible before backtracking.
- **Pehchan (When to use):** Topological sorting; cycle detection; exploring all paths.

---

## Array Implementation

**Question:** How would you implement or utilize `DFS` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>

using namespace std;

void dfs_util(int u, const vector<vector<int>>& adj, vector<bool>& visited) {
    visited[u] = true;
    cout << u << " ";
    for (int v = 0; v < adj.size(); ++v) {
        if (adj[u][v] == 1 && !visited[v]) {
            dfs_util(v, adj, visited);
        }
    }
}

void run_DFS_Array() {
    int V = 4;
    vector<vector<int>> adj = {
        {0, 1, 1, 0},
        {1, 0, 0, 1},
        {1, 0, 0, 1},
        {0, 1, 1, 0}
    };
    
    vector<bool> visited(V, false);
    cout << "DFS (Adjacency Matrix): ";
    for (int i = 0; i < V; ++i) {
        if (!visited[i]) {
            dfs_util(i, adj, visited);
        }
    }
    cout << endl;
}

int main() {
    run_DFS_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `DFS` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <list>

using namespace std;

void dfs_util_list(int u, const vector<list<int>>& adj, vector<bool>& visited) {
    visited[u] = true;
    cout << u << " ";
    for (int v : adj[u]) {
        if (!visited[v]) {
            dfs_util_list(v, adj, visited);
        }
    }
}

void run_DFS_LinkedList() {
    int V = 4;
    vector<list<int>> adj(V);
    adj[0].push_back(1);
    adj[0].push_back(2);
    adj[1].push_back(3);
    adj[2].push_back(3);
    
    vector<bool> visited(V, false);
    cout << "DFS (Adjacency List): ";
    for (int i = 0; i < V; ++i) {
        if (!visited[i]) {
            dfs_util_list(i, adj, visited);
        }
    }
    cout << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `DFS` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>

using namespace std;

struct TreeNode {
    int val;
    TreeNode *left;
    TreeNode *right;
    TreeNode(int x) : val(x), left(NULL), right(NULL) {}
};

void dfs_tree(TreeNode* root) {
    if (!root) return;
    cout << root->val << " "; // Pre-order traversal
    dfs_tree(root->left);
    dfs_tree(root->right);
}

void run_DFS_Tree() {
    TreeNode* root = new TreeNode(1);
    root->left = new TreeNode(2);
    root->right = new TreeNode(3);
    root->left->left = new TreeNode(4);
    root->left->right = new TreeNode(5);
    
    cout << "DFS (Tree Pre-order): ";
    dfs_tree(root);
    cout << endl;
}
```
