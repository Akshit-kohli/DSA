# Kosarajus Algorithm in C++

## Definition & Identification
- **Definition:** Finds SCCs using two passes of DFS and graph transposition.
- **Pehchan (When to use):** Easier to implement SCC algorithm compared to Tarjan.

---

## Array Implementation (Adjacency Matrix)

**Question:** How would you implement `Kosarajus Algorithm` using an Adjacency Matrix in C++?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <stack>

using namespace std;

void dfs1_matrix(int u, const vector<vector<int>>& adj, vector<bool>& visited, stack<int>& st) {
    visited[u] = true;
    for (int v = 0; v < adj.size(); ++v) {
        if (adj[u][v] && !visited[v]) {
            dfs1_matrix(v, adj, visited, st);
        }
    }
    st.push(u);
}

void dfs2_matrix(int u, const vector<vector<int>>& rev_adj, vector<bool>& visited, vector<int>& component) {
    visited[u] = true;
    component.push_back(u);
    for (int v = 0; v < rev_adj.size(); ++v) {
        if (rev_adj[u][v] && !visited[v]) {
            dfs2_matrix(v, rev_adj, visited, component);
        }
    }
}

vector<vector<int>> kosaraju_matrix(const vector<vector<int>>& adj) {
    int n = adj.size();
    vector<bool> visited(n, false);
    stack<int> st;

    for (int i = 0; i < n; ++i) {
        if (!visited[i]) {
            dfs1_matrix(i, adj, visited, st);
        }
    }

    vector<vector<int>> rev_adj(n, vector<int>(n, 0));
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            rev_adj[j][i] = adj[i][j];
        }
    }

    fill(visited.begin(), visited.end(), false);
    vector<vector<int>> sccs;

    while (!st.empty()) {
        int u = st.top();
        st.pop();

        if (!visited[u]) {
            vector<int> component;
            dfs2_matrix(u, rev_adj, visited, component);
            sccs.push_back(component);
        }
    }

    return sccs;
}

int main() {
    vector<vector<int>> adj = {
        {0, 1, 0, 0, 0},
        {0, 0, 1, 0, 0},
        {1, 0, 0, 1, 0},
        {0, 0, 0, 0, 1},
        {0, 0, 0, 1, 0}
    };
    
    vector<vector<int>> sccs = kosaraju_matrix(adj);
    
    cout << "Strongly Connected Components (Matrix):" << endl;
    for (const auto& scc : sccs) {
        for (int node : scc) {
            cout << node << " ";
        }
        cout << endl;
    }
    return 0;
}
```

## Linked List Implementation (Adjacency List)

**Question:** How can `Kosarajus Algorithm` be adapted for an Adjacency List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <stack>

using namespace std;

void dfs1_list(int u, const vector<vector<int>>& adj, vector<bool>& visited, stack<int>& st) {
    visited[u] = true;
    for (int v : adj[u]) {
        if (!visited[v]) {
            dfs1_list(v, adj, visited, st);
        }
    }
    st.push(u);
}

void dfs2_list(int u, const vector<vector<int>>& rev_adj, vector<bool>& visited, vector<int>& component) {
    visited[u] = true;
    component.push_back(u);
    for (int v : rev_adj[u]) {
        if (!visited[v]) {
            dfs2_list(v, rev_adj, visited, component);
        }
    }
}

vector<vector<int>> kosaraju_list(int n, const vector<vector<int>>& adj) {
    vector<bool> visited(n, false);
    stack<int> st;

    for (int i = 0; i < n; ++i) {
        if (!visited[i]) {
            dfs1_list(i, adj, visited, st);
        }
    }

    vector<vector<int>> rev_adj(n);
    for (int u = 0; u < n; ++u) {
        for (int v : adj[u]) {
            rev_adj[v].push_back(u);
        }
    }

    fill(visited.begin(), visited.end(), false);
    vector<vector<int>> sccs;

    while (!st.empty()) {
        int u = st.top();
        st.pop();

        if (!visited[u]) {
            vector<int> component;
            dfs2_list(u, rev_adj, visited, component);
            sccs.push_back(component);
        }
    }

    return sccs;
}

int main_list() {
    int n = 5;
    vector<vector<int>> adj(n);
    adj[0].push_back(1);
    adj[1].push_back(2);
    adj[2].push_back(0);
    adj[2].push_back(3);
    adj[3].push_back(4);
    adj[4].push_back(3);
    
    vector<vector<int>> sccs = kosaraju_list(n, adj);
    
    cout << "Strongly Connected Components (List):" << endl;
    for (const auto& scc : sccs) {
        for (int node : scc) {
            cout << node << " ";
        }
        cout << endl;
    }
    return 0;
}
```
