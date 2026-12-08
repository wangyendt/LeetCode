---
id: "3425"
slug: "longest-special-path"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","array","hash-table","prefix-sum"]
ac_rate: 39.17672107877927
likes: 13
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-special-path/"
leetcode_com_url: "https://leetcode.com/problems/longest-special-path/"
---

# 3425. 最长特殊路径 / Longest Special Path

## 中文题目

给你一棵根节点为节点 `0` 的无向树，树中有 `n` 个节点，编号为 `0` 到 `n - 1` ，这棵树通过一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [ui, vi, lengthi]` 表示节点 `ui` 和 `vi` 之间有一条长度为 `lengthi` 的边。同时给你一个整数数组 `nums` ，其中 `nums[i]` 表示节点 `i` 的值。

**特殊路径** 指的是树中一条从祖先节点 **往下** 到后代节点且经过节点的值 **互不相同** 的路径。

**注意** ，一条路径可以开始和结束于同一节点。

请你返回一个长度为 2 的数组 `result` ，其中 `result[0]` 是 **最长** 特殊路径的 **长度** ，`result[1]` 是所有 **最长**特殊路径中的 **最少** 节点数目。

**示例 1：**

**输入：**edges = \[\[0,1,2\],\[1,2,3\],\[1,3,5\],\[1,4,4\],\[2,5,6\]\], nums = \[2,1,2,1,3,1\]

**输出：**\[6,2\]

**解释：**

#### 下图中，`nums` 所代表节点的值用对应颜色表示。

![](https://assets.leetcode.com/uploads/2024/11/02/tree3.jpeg)

最长特殊路径为 `2 -> 5` 和 `0 -> 1 -> 4` ，两条路径的长度都为 6 。所有特殊路径里，节点数最少的路径含有 2 个节点。

**示例 2：**

**输入：**edges = \[\[1,0,8\]\], nums = \[2,2\]

**输出：**\[0,1\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/11/02/tree4.jpeg)

最长特殊路径为 `0` 和 `1` ，两条路径的长度都为 0 。所有特殊路径里，节点数最少的路径含有 1 个节点。

**提示：**

- `2 <= n <= 5 * 104`
- `edges.length == n - 1`
- `edges[i].length == 3`
- `0 <= ui, vi < n`
- `1 <= lengthi <= 103`
- `nums.length == n`
- `0 <= nums[i] <= 5 * 104`
- 输入保证 `edges` 表示一棵合法的树。

## English Statement

You are given an undirected tree rooted at node `0` with `n` nodes numbered from `0` to `n - 1`, represented by a 2D array `edges` of length `n - 1`, where `edges[i] = [ui, vi, lengthi]` indicates an edge between nodes `ui` and `vi` with length `lengthi`. You are also given an integer array `nums`, where `nums[i]` represents the value at node `i`.

A **special path** is defined as a **downward** path from an ancestor node to a descendant node such that all the values of the nodes in that path are **unique**.

**Note** that a path may start and end at the same node.

Return an array `result` of size 2, where `result[0]` is the **length** of the **longest** special path, and `result[1]` is the **minimum** number of nodes in all *possible* **longest** special paths.

**Example 1:**

**Input:** edges = \[\[0,1,2\],\[1,2,3\],\[1,3,5\],\[1,4,4\],\[2,5,6\]\], nums = \[2,1,2,1,3,1\]

**Output:** \[6,2\]

**Explanation:**

#### In the image below, nodes are colored by their corresponding values in `nums`

![](https://assets.leetcode.com/uploads/2024/11/02/tree3.jpeg)

The longest special paths are `2 -> 5` and `0 -> 1 -> 4`, both having a length of 6. The minimum number of nodes across all longest special paths is 2.

**Example 2:**

**Input:** edges = \[\[1,0,8\]\], nums = \[2,2\]

**Output:** \[0,1\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/11/02/tree4.jpeg)

The longest special paths are `0` and `1`, both having a length of 0. The minimum number of nodes across all longest special paths is 1.

**Constraints:**

- `2 <= n <= 5 * 104`
- `edges.length == n - 1`
- `edges[i].length == 3`
- `0 <= ui, vi < n`
- `1 <= lengthi <= 103`
- `nums.length == n`
- `0 <= nums[i] <= 5 * 104`
- The input is generated such that `edges` represents a valid tree.

## Hints

- Use DFS to traverse the tree and maintain the current path length from the root (starting at 0) to the current node.
- Use prefix sums to calculate the longest path ending at the current node with all unique values.

## Similar Questions

- [T 秒后青蛙的位置](https://leetcode.cn/problems/frog-position-after-t-seconds/) (Hard)
- [最长特殊路径 II](https://leetcode.cn/problems/longest-special-path-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def longestSpecialPath(self, edges: List[List[int]], nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> longestSpecialPath(vector<vector<int>>& edges, vector<int>& nums) {
        
    }
};
```
