# Hierholzers Algorithm in C++

## Definition & Identification
- **Definition:** Finds an Eulerian Path or Circuit in a graph.
- **Pehchan (When to use):** Eulerian path/circuit problems; trace every edge exactly once.

---

## Array Implementation

**Question:** How would you implement or utilize `Hierholzers_Algorithm` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <stack>
#include <algorithm>

using namespace std;

// Array representation usually means Adjacency Matrix
void run_Hierholzers_Algorithm_Array() {
    int V = 3;
    vector<vector<int>> adj = {
        {0, 1, 1},
        {1, 0, 1},
        {1, 1, 0}
    }; // Triangle graph
    
    vector<int> edge_count(V, 0);
    for (int i = 0; i < V; i++) {
        for (int j = 0; j < V; j++) {
            if (adj[i][j]) edge_count[i]++;
        }
    }
    
    stack<int> curr_path;
    vector<int> circuit;
    
    curr_path.push(0);
    int curr_v = 0;
    
    while (!curr_path.empty()) {
        if (edge_count[curr_v]) {
            curr_path.push(curr_v);
            int next_v = -1;
            for (int i = 0; i < V; i++) {
                if (adj[curr_v][i]) {
                    next_v = i;
                    break;
                }
            }
            adj[curr_v][next_v]--;
            adj[next_v][curr_v]--; // if undirected
            edge_count[curr_v]--;
            edge_count[next_v]--;
            curr_v = next_v;
        } else {
            circuit.push_back(curr_v);
            curr_v = curr_path.top();
            curr_path.pop();
        }
    }
    
    cout << "Hierholzer's Algorithm Array (Eulerian Circuit): ";
    for (int i = circuit.size() - 1; i >= 0; i--) {
        cout << circuit[i];
        if (i) cout << " -> ";
    }
    cout << endl;
}

int main() {
    run_Hierholzers_Algorithm_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Hierholzers_Algorithm` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <list>
#include <stack>

using namespace std;

void run_Hierholzers_Algorithm_LinkedList() {
    int V = 3;
    vector<list<int>> adj(V);
    
    // Add edges for a directed triangle graph
    adj[0].push_back(1);
    adj[1].push_back(2);
    adj[2].push_back(0);
    
    vector<int> in(V, 0), out(V, 0);
    for (int i = 0; i < V; i++) {
        for (int v : adj[i]) {
            out[i]++;
            in[v]++;
        }
    }
    
    stack<int> curr_path;
    vector<int> circuit;
    
    curr_path.push(0);
    int curr_v = 0;
    
    while (!curr_path.empty()) {
        if (!adj[curr_v].empty()) {
            curr_path.push(curr_v);
            int next_v = adj[curr_v].front();
            adj[curr_v].pop_front();
            curr_v = next_v;
        } else {
            circuit.push_back(curr_v);
            curr_v = curr_path.top();
            curr_path.pop();
        }
    }
    
    cout << "Hierholzer's Algorithm Linked List (Adjacency List): ";
    for (int i = circuit.size() - 1; i >= 0; i--) {
        cout << circuit[i];
        if (i) cout << " -> ";
    }
    cout << endl;
}
```

## Tree Implementation

**Question:** Demonstrate `Hierholzers_Algorithm` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <vector>

using namespace std;

struct TreeNode {
    int val;
    vector<TreeNode*> children;
    TreeNode(int x) : val(x) {}
};

// A tree has an Eulerian path only if it's a line graph (nodes have degree <= 2)
// This just traverses and collects the path
void getEulerianPathTree(TreeNode* node, vector<int>& path) {
    if (!node) return;
    path.push_back(node->val);
    if (!node->children.empty()) {
        getEulerianPathTree(node->children[0], path); // assuming line graph
    }
}

void run_Hierholzers_Algorithm_Tree() {
    TreeNode* root = new TreeNode(0);
    TreeNode* n1 = new TreeNode(1);
    TreeNode* n2 = new TreeNode(2);
    
    root->children.push_back(n1);
    n1->children.push_back(n2);
    
    vector<int> path;
    getEulerianPathTree(root, path);
    
    cout << "Hierholzer's Algorithm Tree (Path): ";
    for (int i = 0; i < path.size(); i++) {
        cout << path[i];
        if (i < path.size() - 1) cout << " -> ";
    }
    cout << endl;
}
```
