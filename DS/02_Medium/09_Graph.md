# Graph

## What it is
A collection of **nodes (vertices)** connected by **edges**. Unlike trees,
graphs can have cycles, and there's no strict parent-child hierarchy.

## Real world analogy
A social network. Each person is a vertex, each friendship is an edge.
Not everyone has exactly one "parent" like in a tree — connections can go
in any direction and loop back.

## Types
- **Directed vs Undirected** — does edge A→B also imply B→A?
- **Weighted vs Unweighted** — do edges have a cost/distance attached?
- **Cyclic vs Acyclic** — does it contain a loop (a path back to itself)?
- **Connected vs Disconnected** — is there a path between every pair of nodes?

## Representations
1. **Adjacency Matrix** — a 2D array `matrix[i][j] = 1` if edge exists
   between i and j. Simple, but wastes space for sparse graphs.
   Space: O(V²)
2. **Adjacency List** — array/map of lists; `list[i]` contains all nodes
   directly connected to i. Efficient for sparse graphs.
   Space: O(V + E)

| Aspect                | Adjacency Matrix | Adjacency List |
|--------------------------|--------------------|-------------------|
| Space                     | O(V²)              | O(V + E)           |
| Check if edge exists       | O(1)              | O(degree of vertex)|
| Iterate all neighbors        | O(V)            | O(degree of vertex)|

## Traversals
1. **BFS (Breadth-First Search)** — explores level by level using a Queue.
   Finds shortest path in an UNWEIGHTED graph.
2. **DFS (Depth-First Search)** — explores as deep as possible before
   backtracking, using a Stack (or recursion, which uses the call stack).

## Time Complexity
| Operation | Adjacency List | Adjacency Matrix |
|-----------|-------------------|----------------------|
| BFS/DFS     | O(V + E)         | O(V²)                |

## Space Complexity
Traversal needs O(V) extra for the visited-tracking array/set.

## Where it's used
- Maps and navigation (Google Maps - shortest path).
- Social networks (friend suggestions, degrees of separation).
- Web crawling (pages as nodes, links as edges).
- Dependency resolution (build systems, package managers).
- Network routing.

## When to use
Any problem involving relationships/connections between entities that aren't
strictly hierarchical (trees are actually a special case of graphs — acyclic
and connected).


## C++ Implementation

```cpp
// =============================================================
// GRAPH - Adjacency List representation + BFS and DFS traversal
// =============================================================
#include <iostream>
#include <vector>
#include <queue>
using namespace std;

class Graph {
private:
    int numVertices;
    vector<vector<int>> adjList; // adjList[i] = list of neighbors of vertex i

public:
    Graph(int vertices) {
        numVertices = vertices;
        adjList.resize(vertices); // one empty list per vertex
    }

    // Undirected edge: add connection both ways.
    // For a directed graph, you'd only do adjList[u].push_back(v).
    void addEdge(int u, int v) {
        adjList[u].push_back(v);
        adjList[v].push_back(u);
    }

    // BFS: explore level by level using a Queue.
    // Guarantees shortest path (in terms of number of edges) in an
    // unweighted graph, because it visits closer nodes before farther ones.
    void bfs(int start) {
        vector<bool> visited(numVertices, false);
        queue<int> q;

        visited[start] = true; // mark BEFORE pushing, avoids duplicate enqueues
        q.push(start);

        cout << "BFS from " << start << ": ";
        while (!q.empty()) {
            int current = q.front();
            q.pop();
            cout << current << " ";

            // visit all unvisited neighbors, enqueue them for next level
            for (int neighbor : adjList[current]) {
                if (!visited[neighbor]) {
                    visited[neighbor] = true;
                    q.push(neighbor);
                }
            }
        }
        cout << "\n";
    }

    // DFS helper: recursion naturally uses the call stack as our "stack".
    void dfsHelper(int node, vector<bool>& visited) {
        visited[node] = true;
        cout << node << " ";

        for (int neighbor : adjList[node]) {
            if (!visited[neighbor]) {
                dfsHelper(neighbor, visited); // go as deep as possible first
            }
        }
    }

    // DFS: explore as deep as possible before backtracking.
    void dfs(int start) {
        vector<bool> visited(numVertices, false);
        cout << "DFS from " << start << ": ";
        dfsHelper(start, visited);
        cout << "\n";
    }
};

int main() {
    // Building this graph (undirected):
    //   0 - 1
    //   0 - 2
    //   1 - 3
    //   2 - 3
    //   3 - 4
    Graph g(5);
    g.addEdge(0, 1);
    g.addEdge(0, 2);
    g.addEdge(1, 3);
    g.addEdge(2, 3);
    g.addEdge(3, 4);

    g.bfs(0); // 0 1 2 3 4  (level by level)
    g.dfs(0); // 0 1 3 2 4  (goes deep first, exact order depends on adjacency order)

    return 0;
}

```

## 🚀 Advanced Systems & Architecture Insights

### 1. Compressed Sparse Row (CSR) Format
While Adjacency Matrices waste space ($O(V^2)$) and Adjacency Lists cause cache misses (linked lists of edges), high-performance graph processing (used in GPUs, Machine Learning, and Graph Databases) uses the **CSR** format.
CSR uses exactly two flat 1D Arrays:
1. `Edges`: A single massive array containing all destinations tightly packed.
2. `Offsets`: An array of size $V+1$ that simply stores the starting index in the `Edges` array for each vertex.
This guarantees perfect $O(1)$ cache-aligned sequential reads, making Graph traversals (BFS/PageRank) hundreds of times faster.

### 2. Array of Structs (AoS) vs Struct of Arrays (SoA)
If edges have weights, Object-Oriented programmers usually make a `struct Edge { int to, weight; }` and make an array of those (AoS). 
However, Data-Oriented Design dictates we should use two separate arrays: `int to[]` and `int weight[]` (SoA). When traversing a graph just to find connectivity, the CPU doesn't load useless weights into the cache, effectively doubling the available cache capacity.

## 🔬 Hardware, Networking & OS Deep Dive

### 1. PCIe Bandwidth & GPU Graph Processing
When running PageRank or BFS on massive graphs (like Facebook's social graph), CPUs choke on the random memory access. Engineers move the graph to GPUs (VRAM has 1TB/s bandwidth compared to DDR4's 50GB/s). 
The bottleneck becomes the **PCI-Express (PCIe) Bus**. To transfer a graph over PCIe to the GPU, it *must* be in CSR (Compressed Sparse Row) format. Sending Adjacency Lists with pointers over PCIe is impossible because GPU VRAM and CPU RAM have entirely separate physical address spaces.

### 2. Endianness in Networked Graph Processing
When distributed systems (like Apache Spark) send graph partitions across the network, they must convert the integer Vertex IDs to Network Byte Order (Big-Endian). If a Little-Endian x86 server sends an unencoded integer to an ARM server, the ID `1` becomes `16777216`, instantly corrupting the entire graph structure.

## 👑 Masterclass: Security, Scaling & Metaprogramming

### 1. 🛡️ Security: Sybil Attacks & Graph Trust
In decentralized peer-to-peer networks (like Tor or Crypto), a **Sybil Attack** occurs when a single attacker spawns millions of fake nodes to surround a target node, hijacking its graph edges to control all incoming/outgoing data. Defending against this requires analyzing the Graph Topology (e.g., using algorithms like EigenTrust or PageRank) to identify dense, artificially constructed subnetworks and isolate them.

### 2. 🌍 Distributed Systems: Graph Partitioning (Pregel)
When a graph is too large to fit in one server's RAM (e.g., the global web link graph), it must be partitioned across hundreds of machines. But graph algorithms (like finding shortest paths) are highly connected, meaning servers must constantly talk to each other across the network, destroying performance.
Google invented the **Pregel** framework, which uses the Bulk Synchronous Parallel (BSP) model. It flips the paradigm to "Think Like a Vertex": each vertex computes its own state and sends localized messages along its edges to neighbors on other machines, executing in massive synchronized waves.
