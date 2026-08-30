# Trie Operations

## Definition
**What it does:** Prefix tree for efficient string matching and storage.

## Identification (Pehchan)
**When to use it / Signature Trait:** String dictionaries, fast prefix retrieval.

---

## C Implementation

### Array-based Trie Nodes
```c
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <string.h>

#define ALPHABET_SIZE 26

struct TrieNode {
    struct TrieNode *children[ALPHABET_SIZE];
    bool isEndOfWord;
};

struct TrieNode *getNode(void) {
    struct TrieNode *pNode = (struct TrieNode *)malloc(sizeof(struct TrieNode));
    pNode->isEndOfWord = false;
    for (int i = 0; i < ALPHABET_SIZE; i++)
        pNode->children[i] = NULL;
    return pNode;
}

void insert(struct TrieNode *root, const char *key) {
    struct TrieNode *pCrawl = root;
    for (int level = 0; level < strlen(key); level++) {
        int index = key[level] - 'a';
        if (!pCrawl->children[index])
            pCrawl->children[index] = getNode();
        pCrawl = pCrawl->children[index];
    }
    pCrawl->isEndOfWord = true;
}

bool search(struct TrieNode *root, const char *key) {
    struct TrieNode *pCrawl = root;
    for (int level = 0; level < strlen(key); level++) {
        int index = key[level] - 'a';
        if (!pCrawl->children[index])
            return false;
        pCrawl = pCrawl->children[index];
    }
    return (pCrawl != NULL && pCrawl->isEndOfWord);
}

int main() {
    char keys[][8] = {"the", "a", "there", "answer", "any", "by", "bye", "their"};
    struct TrieNode *root = getNode();
    
    for (int i = 0; i < sizeof(keys)/sizeof(keys[0]); i++)
        insert(root, keys[i]);
    
    printf("%s --- %s\n", "the", search(root, "the") ? "Found" : "Not Found");
    printf("%s --- %s\n", "these", search(root, "these") ? "Found" : "Not Found");
    
    return 0;
}
```
