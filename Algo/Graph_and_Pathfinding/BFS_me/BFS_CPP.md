# BFS in C++

## Definition & Identification
- **Definition:** Explores a graph level by level starting from a source node.
- **Pehchan (When to use):** Finding the shortest path in an unweighted graph; level-order traversal.

---

## Array Implementation

**Question:** How would you implement or utilize `BFS` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <queue>

using namespace std;

void run_BFS_Array() {
    // 2D Grid / Adjacency Matrix
    int V = 4;
    vector<vector<int>> adj = {
        {0, 1, 1, 0},
        {1, 0, 0, 1},
        {1, 0, 0, 1},
        {0, 1, 1, 0}
    };
    
    vector<bool> visited(V, false);
    queue<int> q;
    
    int start = 0;
    q.push(start);
    visited[start] = true;
    
    cout << "BFS (Adjacency Matrix): ";
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        cout << u << " ";
        
        for (int v = 0; v < V; ++v) {
            if (adj[u][v] == 1 && !visited[v]) {
                visited[v] = true;
                q.push(v);
            }
        }
    }
    cout << endl;
}

int main() {
    run_BFS_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `BFS` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <queue>
#include <list>

using namespace std;

void run_BFS_LinkedList() {
    int V = 4;
    // Adjacency list representation
    vector<list<int>> adj(V);
    adj[0].push_back(1);
    adj[0].push_back(2);
    adj[1].push_back(0);
    adj[1].push_back(3);
    adj[2].push_back(0);
    adj[2].push_back(3);
    adj[3].push_back(1);
    adj[3].push_back(2);
    
    vector<bool> visited(V, false);
    queue<int> q;
    
    int start = 0;
    q.push(start);
    visited[start] = true;
    
    cout << "BFS (Adjacency List): ";
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        cout << u << " ";
        
        for (int v : adj[u]) {
            if (!visited[v]) {
                visited[v] = true;
                q.push(v);
            }
        }
    }
    cout << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `BFS` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <queue>

using namespace std;

struct TreeNode {
    int val;
    TreeNode *left;
    TreeNode *right;
    TreeNode(int x) : val(x), left(NULL), right(NULL) {}
};

void run_BFS_Tree() {
    TreeNode* root = new TreeNode(1);
    root->left = new TreeNode(2);
    root->right = new TreeNode(3);
    root->left->left = new TreeNode(4);
    root->left->right = new TreeNode(5);
    
    queue<TreeNode*> q;
    if(root) q.push(root);
    
    cout << "BFS (Tree Level Order): ";
    while(!q.empty()) {
        TreeNode* node = q.front();
        q.pop();
        cout << node->val << " ";
        
        if (node->left) q.push(node->left);
        if (node->right) q.push(node->right);
    }
    cout << endl;
}
```
