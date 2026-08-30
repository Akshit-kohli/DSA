# Tarjans Algorithm in C++

## Definition & Identification
- **Definition:** Finds Strongly Connected Components (SCCs) in a directed graph using a single DFS.
- **Pehchan (When to use):** Graph connectivity; analyzing cyclic dependencies.

---

## Array Implementation

**Question:** How would you implement or utilize `Tarjans Algorithm` on an Array (Adjacency Matrix) using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <stack>
#include <algorithm>

using namespace std;

void tarjan_matrix_dfs(int u, const vector<vector<int>>& adj, vector<int>& disc, vector<int>& low, stack<int>& st, vector<bool>& in_stack, int& time, vector<vector<int>>& sccs) {
    disc[u] = low[u] = ++time;
    st.push(u);
    in_stack[u] = true;

    for (int v = 0; v < adj.size(); ++v) {
        if (adj[u][v]) {
            if (disc[v] == -1) {
                tarjan_matrix_dfs(v, adj, disc, low, st, in_stack, time, sccs);
                low[u] = min(low[u], low[v]);
            } else if (in_stack[v]) {
                low[u] = min(low[u], disc[v]);
            }
        }
    }

    if (low[u] == disc[u]) {
        vector<int> scc;
        while (true) {
            int v = st.top();
            st.pop();
            in_stack[v] = false;
            scc.push_back(v);
            if (u == v) break;
        }
        sccs.push_back(scc);
    }
}

vector<vector<int>> tarjans_matrix(const vector<vector<int>>& adj) {
    int n = adj.size();
    vector<int> disc(n, -1), low(n, -1);
    vector<bool> in_stack(n, false);
    stack<int> st;
    int time = 0;
    vector<vector<int>> sccs;

    for (int i = 0; i < n; ++i) {
        if (disc[i] == -1) {
            tarjan_matrix_dfs(i, adj, disc, low, st, in_stack, time, sccs);
        }
    }
    return sccs;
}

int main() {
    vector<vector<int>> adj_matrix = {
        {0, 1, 0, 0, 0},
        {0, 0, 1, 0, 0},
        {1, 0, 0, 1, 0},
        {0, 0, 0, 0, 1},
        {0, 0, 0, 0, 0}
    };
    
    vector<vector<int>> sccs = tarjans_matrix(adj_matrix);
    for (const auto& scc : sccs) {
        cout << "SCC: ";
        for (int node : scc) cout << node << " ";
        cout << endl;
    }
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Tarjans Algorithm` be adapted for a Linked List (Adjacency List) data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>
#include <vector>
#include <stack>
#include <algorithm>

using namespace std;

void tarjan_list_dfs(int u, const vector<list<int>>& adj, vector<int>& disc, vector<int>& low, stack<int>& st, vector<bool>& in_stack, int& time, vector<vector<int>>& sccs) {
    disc[u] = low[u] = ++time;
    st.push(u);
    in_stack[u] = true;

    for (int v : adj[u]) {
        if (disc[v] == -1) {
            tarjan_list_dfs(v, adj, disc, low, st, in_stack, time, sccs);
            low[u] = min(low[u], low[v]);
        } else if (in_stack[v]) {
            low[u] = min(low[u], disc[v]);
        }
    }

    if (low[u] == disc[u]) {
        vector<int> scc;
        while (true) {
            int v = st.top();
            st.pop();
            in_stack[v] = false;
            scc.push_back(v);
            if (u == v) break;
        }
        sccs.push_back(scc);
    }
}

vector<vector<int>> tarjans_list(const vector<list<int>>& adj) {
    int n = adj.size();
    vector<int> disc(n, -1), low(n, -1);
    vector<bool> in_stack(n, false);
    stack<int> st;
    int time = 0;
    vector<vector<int>> sccs;

    for (int i = 0; i < n; ++i) {
        if (disc[i] == -1) {
            tarjan_list_dfs(i, adj, disc, low, st, in_stack, time, sccs);
        }
    }
    return sccs;
}

int main() {
    vector<list<int>> adj_list(5);
    adj_list[0].push_back(1);
    adj_list[1].push_back(2);
    adj_list[2].push_back(0);
    adj_list[2].push_back(3);
    adj_list[3].push_back(4);
    
    vector<vector<int>> sccs = tarjans_list(adj_list);
    for (const auto& scc : sccs) {
        cout << "SCC: ";
        for (int node : scc) cout << node << " ";
        cout << endl;
    }
    return 0;
}
```

## Tree Implementation

**Question:** Demonstrate `Tarjans Algorithm` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <vector>

using namespace std;

struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int x) : val(x), left(NULL), right(NULL) {}
};

// In a Tree (which is a Directed Acyclic Graph), each node forms its own Strongly Connected Component.
void get_tree_sccs(TreeNode* root, vector<vector<int>>& sccs) {
    if (!root) return;
    sccs.push_back({root->val});
    get_tree_sccs(root->left, sccs);
    get_tree_sccs(root->right, sccs);
}

vector<vector<int>> tarjans_tree(TreeNode* root) {
    vector<vector<int>> sccs;
    get_tree_sccs(root, sccs);
    return sccs;
}

int main() {
    TreeNode* root = new TreeNode(1);
    root->left = new TreeNode(2);
    root->right = new TreeNode(3);
    
    vector<vector<int>> sccs = tarjans_tree(root);
    for (const auto& scc : sccs) {
        cout << "SCC: ";
        for (int node : scc) cout << node << " ";
        cout << endl;
    }
    return 0;
}
```
