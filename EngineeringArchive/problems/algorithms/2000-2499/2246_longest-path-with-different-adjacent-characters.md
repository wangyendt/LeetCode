---
id: "2246"
slug: "longest-path-with-different-adjacent-characters"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","graph","topological-sort","array","string"]
ac_rate: 53.18681907005381
likes: 121
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-path-with-different-adjacent-characters/"
leetcode_com_url: "https://leetcode.com/problems/longest-path-with-different-adjacent-characters/"
---

# 2246. 相邻字符不同的最长路径 / Longest Path With Different Adjacent Characters

## 中文题目

给你一棵 **树**（即一个连通、无向、无环图），根节点是节点 `0` ，这棵树由编号从 `0` 到 `n - 1` 的 `n` 个节点组成。用下标从 **0** 开始、长度为 `n` 的数组 `parent` 来表示这棵树，其中 `parent[i]` 是节点 `i` 的父节点，由于节点 `0` 是根节点，所以 `parent[0] == -1` 。

另给你一个字符串 `s` ，长度也是 `n` ，其中 `s[i]` 表示分配给节点 `i` 的字符。

请你找出路径上任意一对相邻节点都没有分配到相同字符的 **最长路径** ，并返回该路径的长度。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/03/25/testingdrawio.png)

```
输入：parent = [-1,0,0,1,1,2], s = "abacbe"
输出：3
解释：任意一对相邻节点字符都不同的最长路径是：0 -> 1 -> 3 。该路径的长度是 3 ，所以返回 3 。
可以证明不存在满足上述条件且比 3 更长的路径。 
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/03/25/graph2drawio.png)

```
输入：parent = [-1,0,0,0], s = "aabc"
输出：3
解释：任意一对相邻节点字符都不同的最长路径是：2 -> 0 -> 3 。该路径的长度为 3 ，所以返回 3 。
```

**提示：**

- `n == parent.length == s.length`
- `1 <= n <= 105`
- 对所有 `i >= 1` ，`0 <= parent[i] <= n - 1` 均成立
- `parent[0] == -1`
- `parent` 表示一棵有效的树
- `s` 仅由小写英文字母组成

## English Statement

You are given a **tree** (i.e. a connected, undirected graph that has no cycles) **rooted** at node `0` consisting of `n` nodes numbered from `0` to `n - 1`. The tree is represented by a **0-indexed** array `parent` of size `n`, where `parent[i]` is the parent of node `i`. Since node `0` is the root, `parent[0] == -1`.

You are also given a string `s` of length `n`, where `s[i]` is the character assigned to node `i`.

Return *the length of the **longest path** in the tree such that no pair of **adjacent** nodes on the path have the same character assigned to them.*

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/03/25/testingdrawio.png)

```
Input: parent = [-1,0,0,1,1,2], s = "abacbe"
Output: 3
Explanation: The longest path where each two adjacent nodes have different characters in the tree is the path: 0 -> 1 -> 3. The length of this path is 3, so 3 is returned.
It can be proven that there is no longer path that satisfies the conditions. 
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/03/25/graph2drawio.png)

```
Input: parent = [-1,0,0,0], s = "aabc"
Output: 3
Explanation: The longest path where each two adjacent nodes have different characters is the path: 2 -> 0 -> 3. The length of this path is 3, so 3 is returned.
```

**Constraints:**

- `n == parent.length == s.length`
- `1 <= n <= 105`
- `0 <= parent[i] <= n - 1` for all `i >= 1`
- `parent[0] == -1`
- `parent` represents a valid tree.
- `s` consists of only lowercase English letters.

## Hints

- Do a DFS from the root. At each node, calculate the longest path we can make from two branches of that subtree.
- To do that, we need to find the length of the longest path from each of the node’s children.

## Similar Questions

- [二叉树的直径](https://leetcode.cn/problems/diameter-of-binary-tree/) (Easy)
- [最长同值路径](https://leetcode.cn/problems/longest-univalue-path/) (Medium)
- [选择边来最大化树的得分](https://leetcode.cn/problems/choose-edges-to-maximize-score-in-a-tree/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestPath(self, parent: List[int], s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestPath(vector<int>& parent, string s) {
        
    }
};
```
