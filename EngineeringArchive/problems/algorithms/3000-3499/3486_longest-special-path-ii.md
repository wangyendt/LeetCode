---
id: "3486"
slug: "longest-special-path-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","array","hash-table","prefix-sum"]
ac_rate: 40.52962298025135
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-special-path-ii/"
leetcode_com_url: "https://leetcode.com/problems/longest-special-path-ii/"
---

# 3486. 最长特殊路径 II / Longest Special Path II

## 中文题目

给你一棵无向树，根节点为 `0`，树有 `n` 个节点，节点编号从 `0` 到 `n - 1`。这个树由一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [ui, vi, lengthi]` 表示节点 `ui` 和 `vi` 之间有一条长度为 `lengthi` 的边。同时给你一个整数数组 `nums`，其中 `nums[i]` 表示节点 `i` 的值。

一条 **特殊路径** 定义为一个从祖先节点到子孙节点的 **向下** 路径，路径中所有节点值都是唯一的，最多允许有一个值出现两次。

返回一个大小为 2 的数组 `result`，其中 `result[0]` 是 **最长** 特殊路径的 **长度** ，`result[1]` 是所有 **最长** 特殊路径中的 **最少** 节点数。

**示例 1：**

**输入：** edges = \[\[0,1,1\],\[1,2,3\],\[1,3,1\],\[2,4,6\],\[4,7,2\],\[3,5,2\],\[3,6,5\],\[6,8,3\]\], nums = \[1,1,0,3,1,2,1,1,0\]

**输出：** \[9,3\]

**解释：**

在下图中，节点的颜色代表它们在 `nums` 中的对应值。

![](https://assets.leetcode.com/uploads/2025/02/18/e1.png)

最长的特殊路径是 `1 -> 2 -> 4` 和 `1 -> 3 -> 6 -> 8`，两者的长度都是 9。所有最长特殊路径中最小的节点数是 3 。

**示例 2：**

**输入：** edges = \[\[1,0,3\],\[0,2,4\],\[0,3,5\]\], nums = \[1,1,0,2\]

**输出：** \[5,2\]

**解释：**

![](https://assets.leetcode.com/uploads/2025/02/18/e2.png)

最长路径是 `0 -> 3`，由 2 个节点组成，长度为 5。

**提示：**

- `2 <= n <= 5 * 104`
- `edges.length == n - 1`
- `edges[i].length == 3`
- `0 <= ui, vi < n`
- `1 <= lengthi <= 103`
- `nums.length == n`
- `0 <= nums[i] <= 5 * 104`
- 输入保证 `edges` 是一棵有效的树。

## English Statement

You are given an undirected tree rooted at node `0`, with `n` nodes numbered from `0` to `n - 1`. This is represented by a 2D array `edges` of length `n - 1`, where `edges[i] = [ui, vi, lengthi]` indicates an edge between nodes `ui` and `vi` with length `lengthi`. You are also given an integer array `nums`, where `nums[i]` represents the value at node `i`.

A **special path** is defined as a **downward** path from an ancestor node to a descendant node in which all node values are **distinct**, except for **at most** one value that may appear twice.

Return an array `result` of size 2, where `result[0]` is the **length** of the **longest** special path, and `result[1]` is the **minimum** number of nodes in all *possible* **longest** special paths.

**Example 1:**

**Input:** edges = \[\[0,1,1\],\[1,2,3\],\[1,3,1\],\[2,4,6\],\[4,7,2\],\[3,5,2\],\[3,6,5\],\[6,8,3\]\], nums = \[1,1,0,3,1,2,1,1,0\]

**Output:** \[9,3\]

**Explanation:**

In the image below, nodes are colored by their corresponding values in `nums`.

![](https://assets.leetcode.com/uploads/2025/02/18/e1.png)

The longest special paths are `1 -> 2 -> 4` and `1 -> 3 -> 6 -> 8`, both having a length of 9. The minimum number of nodes across all longest special paths is 3.

**Example 2:**

**Input:** edges = \[\[1,0,3\],\[0,2,4\],\[0,3,5\]\], nums = \[1,1,0,2\]

**Output:** \[5,2\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/02/18/e2.png)

The longest path is `0 -> 3` consisting of 2 nodes with a length of 5.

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

- Maintain a special path (from root to current node) dynamically.
- Also, maintain the positions of each value on the path so we can adjust the start point of the path.
- Use prefix sum to calculate the path length.

## Similar Questions

- [最长特殊路径](https://leetcode.cn/problems/longest-special-path/) (Hard)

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
