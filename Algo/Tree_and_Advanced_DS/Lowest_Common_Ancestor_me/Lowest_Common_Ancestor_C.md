# Lowest Common Ancestor

## Definition
**What it does:** Finding the lowest node in a tree that has both nodes as descendants.

## Identification (Pehchan)
**When to use it / Signature Trait:** Tree distance queries, common ancestry.

---

## C Implementation

### Binary Tree LCA
```c
#include <stdio.h>
#include <stdlib.h>

struct TreeNode {
    int data;
    struct TreeNode *left, *right;
};

struct TreeNode* createNode(int data) {
    struct TreeNode* newNode = (struct TreeNode*)malloc(sizeof(struct TreeNode));
    newNode->data = data;
    newNode->left = newNode->right = NULL;
    return newNode;
}

struct TreeNode* lowestCommonAncestor(struct TreeNode* root, struct TreeNode* p, struct TreeNode* q) {
    if (root == NULL || root == p || root == q)
        return root;
    struct TreeNode* left = lowestCommonAncestor(root->left, p, q);
    struct TreeNode* right = lowestCommonAncestor(root->right, p, q);
    if (left != NULL && right != NULL)
        return root;
    return left != NULL ? left : right;
}

int main() {
    struct TreeNode* root = createNode(1);
    root->left = createNode(2);
    root->right = createNode(3);
    root->left->left = createNode(4);
    root->left->right = createNode(5);
    
    struct TreeNode* ans = lowestCommonAncestor(root, root->left->left, root->left->right);
    if (ans)
        printf("LCA of 4 and 5 is %d\n", ans->data);
    return 0;
}
```
