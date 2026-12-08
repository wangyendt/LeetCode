---
id: "1938"
slug: "maximum-genetic-difference-query"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","depth-first-search","trie","array","hash-table"]
ac_rate: 46.116361488481985
likes: 55
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-genetic-difference-query/"
leetcode_com_url: "https://leetcode.com/problems/maximum-genetic-difference-query/"
---

# 1938. 查询最大基因差 / Maximum Genetic Difference Query

## 中文题目

给你一棵 `n` 个节点的有根树，节点编号从 `0` 到 `n - 1` 。每个节点的编号表示这个节点的 **独一无二的基因值** （也就是说节点 `x` 的基因值为 `x`）。两个基因值的 **基因差** 是两者的 **异或和** 。给你整数数组 `parents` ，其中 `parents[i]` 是节点 `i` 的父节点。如果节点 `x` 是树的 **根** ，那么 `parents[x] == -1` 。

给你查询数组 `queries` ，其中 `queries[i] = [nodei, vali]` 。对于查询 `i` ，请你找到 `vali` 和 `pi` 的 **最大基因差** ，其中 `pi` 是节点 `nodei` 到根之间的任意节点（包含 `nodei` 和根节点）。更正式的，你想要最大化 `vali XOR pi`<sub> </sub>。

请你返回数组 `ans` ，其中 `ans[i]` 是第 `i` 个查询的答案。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/06/29/c1.png)

```
输入：parents = [-1,0,1,1], queries = [[0,2],[3,2],[2,5]]
输出：[2,3,7]
解释：查询数组处理如下：
- [0,2]：最大基因差的对应节点为 0 ，基因差为 2 XOR 0 = 2 。
- [3,2]：最大基因差的对应节点为 1 ，基因差为 2 XOR 1 = 3 。
- [2,5]：最大基因差的对应节点为 2 ，基因差为 5 XOR 2 = 7 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/06/29/c2.png)

```
输入：parents = [3,7,-1,2,0,7,0,2], queries = [[4,6],[1,15],[0,5]]
输出：[6,14,7]
解释：查询数组处理如下：
- [4,6]：最大基因差的对应节点为 0 ，基因差为 6 XOR 0 = 6 。
- [1,15]：最大基因差的对应节点为 1 ，基因差为 15 XOR 1 = 14 。
- [0,5]：最大基因差的对应节点为 2 ，基因差为 5 XOR 2 = 7 。
```

**提示：**

- `2 <= parents.length <= 105`
- 对于每个 **不是** 根节点的 `i` ，有 `0 <= parents[i] <= parents.length - 1` 。
- `parents[root] == -1`
- `1 <= queries.length <= 3 * 104`
- `0 <= nodei <= parents.length - 1`
- `0 <= vali <= 2 * 105`

## English Statement

There is a rooted tree consisting of `n` nodes numbered `0` to `n - 1`. Each node's number denotes its **unique genetic value** (i.e. the genetic value of node `x` is `x`). The **genetic difference** between two genetic values is defined as the **bitwise-****XOR** of their values. You are given the integer array `parents`, where `parents[i]` is the parent for node `i`. If node `x` is the **root** of the tree, then `parents[x] == -1`.

You are also given the array `queries` where `queries[i] = [nodei, vali]`. For each query `i`, find the **maximum genetic difference** between `vali` and `pi`, where `pi` is the genetic value of any node that is on the path between `nodei` and the root (including `nodei` and the root). More formally, you want to maximize `vali XOR pi`.

Return *an array* `ans` *where* `ans[i]` *is the answer to the* `ith` *query*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/06/29/c1.png)

```
Input: parents = [-1,0,1,1], queries = [[0,2],[3,2],[2,5]]
Output: [2,3,7]
Explanation: The queries are processed as follows:
- [0,2]: The node with the maximum genetic difference is 0, with a difference of 2 XOR 0 = 2.
- [3,2]: The node with the maximum genetic difference is 1, with a difference of 2 XOR 1 = 3.
- [2,5]: The node with the maximum genetic difference is 2, with a difference of 5 XOR 2 = 7.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/06/29/c2.png)

```
Input: parents = [3,7,-1,2,0,7,0,2], queries = [[4,6],[1,15],[0,5]]
Output: [6,14,7]
Explanation: The queries are processed as follows:
- [4,6]: The node with the maximum genetic difference is 0, with a difference of 6 XOR 0 = 6.
- [1,15]: The node with the maximum genetic difference is 1, with a difference of 15 XOR 1 = 14.
- [0,5]: The node with the maximum genetic difference is 2, with a difference of 5 XOR 2 = 7.
```

**Constraints:**

- `2 <= parents.length <= 105`
- `0 <= parents[i] <= parents.length - 1` for every node `i` that is **not** the root.
- `parents[root] == -1`
- `1 <= queries.length <= 3 * 104`
- `0 <= nodei <= parents.length - 1`
- `0 <= vali <= 2 * 105`

## Hints

- How can we use a trie to store all the XOR values in the path from a node to the root?
- How can we dynamically add the XOR values with a DFS search?

## Similar Questions

- [与数组中元素的最大异或值](https://leetcode.cn/problems/maximum-xor-with-an-element-from-array/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxGeneticDifference(self, parents: List[int], queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> maxGeneticDifference(vector<int>& parents, vector<vector<int>>& queries) {
        
    }
};
```
