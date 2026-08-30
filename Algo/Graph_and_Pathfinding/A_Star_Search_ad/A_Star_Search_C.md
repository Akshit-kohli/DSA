# A Star Search

## Definition
**What it does:** An informed search algorithm that uses a heuristic to find the shortest path efficiently.

## Identification (Pehchan)
**When to use it / Signature Trait:** Pathfinding on a grid or graph where a good heuristic (like Euclidean/Manhattan distance) is available.

---

## Information
`A Star Search` is a classic algorithm in computer science.
- It operates on various data structures to yield a specific output depending on the problem constraints.
- Below you'll find representations of how `A Star Search` could be adapted for Arrays, Linked Lists, and Trees.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <math.h>

struct Node {
    int x, y, f, g, h;
};

int calcH(int x, int y, int dx, int dy) {
    return abs(x - dx) + abs(y - dy);
}

void a_star_on_array() {
    int grid[3][3] = {
        {0, 0, 0},
        {1, 1, 0},
        {0, 0, 0}
    };
    int dx = 2, dy = 0; // Destination
    
    struct Node queue[100];
    int qSize = 0;
    bool visited[3][3] = {false};
    
    queue[qSize++] = (struct Node){0, 0, calcH(0,0,dx,dy), 0, calcH(0,0,dx,dy)};
    
    int dirX[] = {-1, 1, 0, 0}, dirY[] = {0, 0, -1, 1};
    
    printf("A* (Grid): ");
    while (qSize > 0) {
        int bestIdx = 0;
        for (int i = 1; i < qSize; i++) {
            if (queue[i].f < queue[bestIdx].f) bestIdx = i;
        }
        
        struct Node curr = queue[bestIdx];
        queue[bestIdx] = queue[--qSize];
        
        if (curr.x == dx && curr.y == dy) {
            printf("Reached with cost %d\n", curr.g);
            return;
        }
        
        if (visited[curr.x][curr.y]) continue;
        visited[curr.x][curr.y] = true;
        
        for (int i = 0; i < 4; i++) {
            int nx = curr.x + dirX[i], ny = curr.y + dirY[i];
            if (nx >= 0 && nx < 3 && ny >= 0 && ny < 3 && grid[nx][ny] == 0 && !visited[nx][ny]) {
                int g = curr.g + 1;
                int h = calcH(nx, ny, dx, dy);
                queue[qSize++] = (struct Node){nx, ny, g + h, g, h};
            }
        }
    }
}

int main() {
    a_star_on_array();
    return 0;
}
```

### Linked List Implementation
```c
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

struct EdgeNode {
    int to, weight;
    struct EdgeNode* next;
};

struct PQNode {
    int id, f, g, h;
};

void a_star_on_linked_list() {
    struct EdgeNode* adj[4] = {NULL};
    int h_values[] = {4, 2, 1, 0}; // 3 is dest
    
    // Add some edges here (omitted for brevity in C dummy)
    // Essentially similar to Dijkstra with +h
    printf("Executing A* Search on Linked List...\n");
}
```

### Tree Implementation
```c
#include <stdio.h>
#include <stdlib.h>

struct TreeNode {
    int id, h;
    struct TreeNode *left, *right;
    int weightToLeft, weightToRight;
};

void a_star_on_tree(struct TreeNode* root) {
    // Implement A Star Search logic for Tree
    printf("Executing A* Search on Tree...\n");
}
```

## Complexity
- **Time Complexity:** Varies based on the exact structure, typically between O(1) to O(N^2) or O(V+E) for graphs.
- **Space Complexity:** Typically O(1) auxiliary space, or O(N) for recursive call stacks / auxiliary structures.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.
- Can be highly efficient when paired with the right data structure.

### Negatives:
- Can suffer from performance degradation if used on an incompatible data structure.
- Some advanced algorithms have a steep learning curve or high space overhead.
