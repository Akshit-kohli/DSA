# A Star Search in C++

## Definition & Identification
- **Definition:** An informed search algorithm that uses a heuristic to find the shortest path efficiently.
- **Pehchan (When to use):** Pathfinding on a grid or graph where a good heuristic (like Euclidean/Manhattan distance) is available.

---

## Array Implementation

**Question:** How would you implement or utilize `A Star Search` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <queue>
#include <cmath>

using namespace std;

struct Node {
    int x, y, f, g, h;
    bool operator>(const Node& other) const { return f > other.f; }
};

void run_A_Star_Search_Array() {
    int grid[3][3] = {
        {0, 0, 0},
        {1, 1, 0},
        {0, 0, 0}
    };
    pair<int, int> src = {0, 0}, dest = {2, 0};
    
    auto calcH = [&](int x, int y) { return abs(x - dest.first) + abs(y - dest.second); };
    priority_queue<Node, vector<Node>, greater<Node>> pq;
    
    pq.push({src.first, src.second, calcH(src.first, src.second), 0, calcH(src.first, src.second)});
    vector<vector<bool>> visited(3, vector<bool>(3, false));
    
    int dx[] = {-1, 1, 0, 0}, dy[] = {0, 0, -1, 1};
    
    cout << "A* on Grid: ";
    while (!pq.empty()) {
        Node curr = pq.top(); pq.pop();
        
        if (curr.x == dest.first && curr.y == dest.second) {
            cout << "Reached Destination with cost " << curr.g << endl;
            return;
        }
        
        if (visited[curr.x][curr.y]) continue;
        visited[curr.x][curr.y] = true;
        
        for (int i = 0; i < 4; i++) {
            int nx = curr.x + dx[i], ny = curr.y + dy[i];
            if (nx >= 0 && nx < 3 && ny >= 0 && ny < 3 && grid[nx][ny] == 0 && !visited[nx][ny]) {
                int g = curr.g + 1;
                int h = calcH(nx, ny);
                pq.push({nx, ny, g + h, g, h});
            }
        }
    }
}

int main() {
    run_A_Star_Search_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `A Star Search` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <list>
#include <queue>
#include <cmath>

using namespace std;

struct Edge { int to, weight; };
struct GraphNode {
    int id, f, g, h;
    bool operator>(const GraphNode& other) const { return f > other.f; }
};

void run_A_Star_Search_LinkedList() {
    int V = 4;
    vector<list<Edge>> adj(V);
    adj[0].push_back({1, 1}); adj[0].push_back({2, 4});
    adj[1].push_back({2, 2}); adj[1].push_back({3, 5});
    adj[2].push_back({3, 1});
    
    int h_values[] = {4, 2, 1, 0}; // Heuristics to dest (3)
    int src = 0, dest = 3;
    
    priority_queue<GraphNode, vector<GraphNode>, greater<GraphNode>> pq;
    vector<bool> visited(V, false);
    
    pq.push({src, h_values[src], 0, h_values[src]});
    
    cout << "A* on Adjacency List: ";
    while (!pq.empty()) {
        GraphNode curr = pq.top(); pq.pop();
        
        if (curr.id == dest) {
            cout << "Reached node " << dest << " with cost " << curr.g << endl;
            return;
        }
        if (visited[curr.id]) continue;
        visited[curr.id] = true;
        
        for (auto& edge : adj[curr.id]) {
            if (!visited[edge.to]) {
                int g = curr.g + edge.weight;
                int h = h_values[edge.to];
                pq.push({edge.to, g + h, g, h});
            }
        }
    }
}
```

## Tree Implementation

**Question:** Demonstrate `A Star Search` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <queue>

using namespace std;

struct TreeNode {
    int id, h;
    vector<pair<TreeNode*, int>> children;
    TreeNode(int i, int heuristic) : id(i), h(heuristic) {}
};

struct State {
    TreeNode* node;
    int f, g;
    bool operator>(const State& other) const { return f > other.f; }
};

void run_A_Star_Search_Tree() {
    TreeNode* root = new TreeNode(0, 5);
    TreeNode* child1 = new TreeNode(1, 3);
    TreeNode* child2 = new TreeNode(2, 4);
    TreeNode* target = new TreeNode(3, 0); // Dest
    
    root->children.push_back({child1, 2});
    root->children.push_back({child2, 1});
    child1->children.push_back({target, 3});
    child2->children.push_back({target, 5});
    
    priority_queue<State, vector<State>, greater<State>> pq;
    pq.push({root, root->h, 0});
    
    cout << "A* on Tree: ";
    while (!pq.empty()) {
        State curr = pq.top(); pq.pop();
        
        if (curr.node->id == 3) {
            cout << "Reached target with cost " << curr.g << endl;
            return;
        }
        
        for (auto& child : curr.node->children) {
            int g = curr.g + child.second;
            int f = g + child.first->h;
            pq.push({child.first, f, g});
        }
    }
}
```
