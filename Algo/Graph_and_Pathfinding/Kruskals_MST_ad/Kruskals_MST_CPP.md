# Kruskals MST in C++

## Definition & Identification
- **Definition:** Builds a Minimum Spanning Tree by sorting edges and adding them if they don't form a cycle.
- **Pehchan (When to use):** Sparse graphs; finding the cheapest way to connect all nodes.

---

## Array Implementation (Adjacency Matrix)

**Question:** How would you implement or utilize `Kruskals MST` using an Adjacency Matrix in C++?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

struct Edge {
    int u, v, weight;
    bool operator<(Edge const& other) {
        return weight < other.weight;
    }
};

class DSU {
    vector<int> parent, rank;
public:
    DSU(int n) {
        parent.resize(n);
        rank.resize(n, 0);
        for(int i = 0; i < n; i++) parent[i] = i;
    }
    int find(int i) {
        if (parent[i] == i)
            return i;
        return parent[i] = find(parent[i]);
    }
    void unite(int i, int j) {
        int root_i = find(i);
        int root_j = find(j);
        if (root_i != root_j) {
            if (rank[root_i] < rank[root_j])
                parent[root_i] = root_j;
            else if (rank[root_i] > rank[root_j])
                parent[root_j] = root_i;
            else {
                parent[root_j] = root_i;
                rank[root_i]++;
            }
        }
    }
};

void run_Kruskals_MST_Array(const vector<vector<int>>& adjMatrix) {
    int n = adjMatrix.size();
    vector<Edge> edges;
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            if (adjMatrix[i][j] != 0) {
                edges.push_back({i, j, adjMatrix[i][j]});
            }
        }
    }

    sort(edges.begin(), edges.end());

    DSU dsu(n);
    int mst_weight = 0;
    cout << "Edges in MST (Adjacency Matrix):\n";
    for (Edge e : edges) {
        if (dsu.find(e.u) != dsu.find(e.v)) {
            dsu.unite(e.u, e.v);
            mst_weight += e.weight;
            cout << e.u << " - " << e.v << " : " << e.weight << "\n";
        }
    }
    cout << "Total MST Weight: " << mst_weight << endl;
}

int main() {
    vector<vector<int>> adjMatrix = {
        {0, 2, 0, 6, 0},
        {2, 0, 3, 8, 5},
        {0, 3, 0, 0, 7},
        {6, 8, 0, 0, 9},
        {0, 5, 7, 9, 0},
    };
    run_Kruskals_MST_Array(adjMatrix);
    return 0;
}
```

## Linked List Implementation (Adjacency List)

**Question:** How can `Kruskals MST` be adapted for an Adjacency List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

struct Edge {
    int u, v, weight;
    bool operator<(Edge const& other) {
        return weight < other.weight;
    }
};

class DSU {
    vector<int> parent, rank;
public:
    DSU(int n) {
        parent.resize(n);
        rank.resize(n, 0);
        for(int i = 0; i < n; i++) parent[i] = i;
    }
    int find(int i) {
        if (parent[i] == i)
            return i;
        return parent[i] = find(parent[i]);
    }
    void unite(int i, int j) {
        int root_i = find(i);
        int root_j = find(j);
        if (root_i != root_j) {
            if (rank[root_i] < rank[root_j])
                parent[root_i] = root_j;
            else if (rank[root_i] > rank[root_j])
                parent[root_j] = root_i;
            else {
                parent[root_j] = root_i;
                rank[root_i]++;
            }
        }
    }
};

void run_Kruskals_MST_LinkedList(const vector<vector<pair<int, int>>>& adjList) {
    int n = adjList.size();
    vector<Edge> edges;
    for (int u = 0; u < n; u++) {
        for (auto edge : adjList[u]) {
            int v = edge.first;
            int weight = edge.second;
            if (u < v) { // Avoid duplicate edges
                edges.push_back({u, v, weight});
            }
        }
    }

    sort(edges.begin(), edges.end());

    DSU dsu(n);
    int mst_weight = 0;
    cout << "Edges in MST (Adjacency List):\n";
    for (Edge e : edges) {
        if (dsu.find(e.u) != dsu.find(e.v)) {
            dsu.unite(e.u, e.v);
            mst_weight += e.weight;
            cout << e.u << " - " << e.v << " : " << e.weight << "\n";
        }
    }
    cout << "Total MST Weight: " << mst_weight << endl;
}

int main() {
    vector<vector<pair<int, int>>> adjList(5);
    adjList[0] = {{1, 2}, {3, 6}};
    adjList[1] = {{0, 2}, {2, 3}, {3, 8}, {4, 5}};
    adjList[2] = {{1, 3}, {4, 7}};
    adjList[3] = {{0, 6}, {1, 8}, {4, 9}};
    adjList[4] = {{1, 5}, {2, 7}, {3, 9}};
    
    run_Kruskals_MST_LinkedList(adjList);
    return 0;
}
```

## Tree Implementation

**Question:** Demonstrate `Kruskals MST` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <vector>

using namespace std;

// A tree is already a Minimum Spanning Tree of itself if it's the only graph component.
// Running Kruskal's on a tree will simply return all its edges.
void run_Kruskals_MST_Tree() {
    cout << "A tree is already a Minimum Spanning Tree." << endl;
    cout << "Running Kruskal's on a tree yields the tree itself." << endl;
}

int main() {
    run_Kruskals_MST_Tree();
    return 0;
}
```
