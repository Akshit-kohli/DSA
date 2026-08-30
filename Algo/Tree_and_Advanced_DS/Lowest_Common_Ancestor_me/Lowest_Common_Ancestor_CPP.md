# Lowest Common Ancestor in C++

## Definition & Identification
- **Definition:** Finding the lowest node in a tree that has both nodes as descendants.
- **Pehchan (When to use):** Tree distance queries, common ancestry.

---

## Implementation (Binary Lifting)

**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <cmath>

using namespace std;

class TreeLCA {
    int n, l;
    vector<vector<int>> adj;
    int timer;
    vector<int> tin, tout;
    vector<vector<int>> up;

    void dfs(int v, int p) {
        tin[v] = ++timer;
        up[v][0] = p;
        for (int i = 1; i <= l; ++i)
            up[v][i] = up[up[v][i-1]][i-1];

        for (int u : adj[v]) {
            if (u != p)
                dfs(u, v);
        }
        tout[v] = ++timer;
    }

    bool is_ancestor(int u, int v) {
        return tin[u] <= tin[v] && tout[u] >= tout[v];
    }

public:
    TreeLCA(int nodes, const vector<pair<int, int>>& edges, int root = 0) {
        n = nodes;
        adj.resize(n);
        for(auto e : edges) {
            adj[e.first].push_back(e.second);
            adj[e.second].push_back(e.first);
        }
        tin.resize(n);
        tout.resize(n);
        timer = 0;
        l = ceil(log2(n));
        up.assign(n, vector<int>(l + 1));
        dfs(root, root);
    }

    int lca(int u, int v) {
        if (is_ancestor(u, v)) return u;
        if (is_ancestor(v, u)) return v;
        for (int i = l; i >= 0; --i) {
            if (!is_ancestor(up[u][i], v))
                u = up[u][i];
        }
        return up[u][0];
    }
};

int main() {
    vector<pair<int, int>> edges = {{0, 1}, {0, 2}, {1, 3}, {1, 4}, {2, 5}};
    TreeLCA t(6, edges);
    cout << "LCA of 3 and 4: " << t.lca(3, 4) << endl;
    cout << "LCA of 3 and 5: " << t.lca(3, 5) << endl;
    return 0;
}
```
