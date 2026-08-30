# N Queens in C++

## Definition & Identification
- **Definition:** Places N queens on an NxN chessboard so none attack each other.
- **Pehchan (When to use):** Classic backtracking; state-space search constraints.

---

## Standard Implementation (2D Array/Grid)

**Question:** How would you implement `N Queens` using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <string>

using namespace std;

class Solution {
public:
    void solve(int col, vector<string>& board, vector<vector<string>>& ans, int n) {
        if (col == n) {
            ans.push_back(board);
            return;
        }
        for (int row = 0; row < n; row++) {
            if (isSafe(row, col, board, n)) {
                board[row][col] = 'Q';
                solve(col + 1, board, ans, n);
                board[row][col] = '.';
            }
        }
    }

    bool isSafe(int row, int col, const vector<string>& board, int n) {
        int duprow = row;
        int dupcol = col;

        while (row >= 0 && col >= 0) {
            if (board[row][col] == 'Q') return false;
            row--;
            col--;
        }

        col = dupcol;
        row = duprow;
        while (col >= 0) {
            if (board[row][col] == 'Q') return false;
            col--;
        }

        row = duprow;
        col = dupcol;
        while (row < n && col >= 0) {
            if (board[row][col] == 'Q') return false;
            row++;
            col--;
        }

        return true;
    }

    vector<vector<string>> solveNQueens(int n) {
        vector<vector<string>> ans;
        vector<string> board(n, string(n, '.'));
        solve(0, board, ans, n);
        return ans;
    }
};

int main() {
    Solution sol;
    int n = 4;
    vector<vector<string>> ans = sol.solveNQueens(n);
    for (size_t i = 0; i < ans.size(); i++) {
        cout << "Arrangement " << i + 1 << ":\n";
        for (size_t j = 0; j < ans[i].size(); j++) {
            cout << ans[i][j] << "\n";
        }
        cout << "\n";
    }
    return 0;
}
```

*Note: Linked List and Tree implementations are not provided as N-Queens is inherently a grid-based backtracking problem best represented by a 2D array or list of strings.*
