---
id: "3812"
slug: "minimum-edge-toggles-on-a-tree"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","graph","topological-sort","sorting"]
ac_rate: 70.14829142488718
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-edge-toggles-on-a-tree/"
leetcode_com_url: "https://leetcode.com/problems/minimum-edge-toggles-on-a-tree/"
---

# 3812. 翻转树上最少边 / Minimum Edge Toggles on a Tree

## 中文题目

给你一棵包含 `n` 个节点的 **无向树**，节点编号从 0 到 `n - 1`。该树由长度为 `n - 1` 的二维整数数组 `edges` 表示，其中 `edges[i] = [ai, bi]` 表示树中节点 `ai` 和 `bi` 之间存在一条边。

另外给你两个长度为 `n` 的 **二进制** 字符串 `start` 和 `target`。对于每个节点 `x`，`start[x]` 是其初始颜色，而 `target[x]` 是其目标颜色。

在一次操作中，你可以选择下标为 `i` 的一条边并 **翻转** 它的两个端点。也就是说，如果这条边是 `[u, v]`，那么节点 `u` 和 `v` 的颜色 **各自** 从 `'0'` 变为 `'1'`，或者从 `'1'` 变为 `'0'`。

返回一个边下标数组，执行这些边对应的操作可以将 `start` 转换为 `target`。在所有有效序列中找出 **长度最短** 的序列，以 **升序** 返回边下标。

如果无法将 `start` 转换为 `target`，则返回一个仅包含单个元素 -1 的数组。

**示例 1：**

**![](https://assets.leetcode.com/uploads/2025/12/18/example1.png)**

**输入：** n = 3, edges = \[\[0,1\],\[1,2\]\], start = "010", target = "100"

**输出：** \[0\]

**解释：**

翻转下标为 0 的边，这会改变节点 0 和 1 的颜色。  
 字符串从 `"010"` 变为 `"100"`，与目标匹配。

**示例 2：**

**![](https://assets.leetcode.com/uploads/2025/12/18/example2.png)**

**输入：** n = 7, edges = \[\[0,1\],\[1,2\],\[2,3\],\[3,4\],\[3,5\],\[1,6\]\], start = "0011000", target = "0010001"

**输出：** \[1,2,5\]

**解释：**

- 翻转下标为 1 的边，改变节点 1 和 2 的颜色。
- 翻转下标为 2 的边，改变节点 2 和 3 的颜色。
- 翻转下标为 5 的边，改变节点 1 和 6 的颜色。

执行这些操作后，结果字符串变为 `"0010001"`，与目标匹配。

**示例 3：**

**![](https://assets.leetcode.com/uploads/2025/12/18/example3.png)**

**输入：** n = 2, edges = \[\[0,1\]\], start = "00", target = "01"

**输出：** \[-1\]

**解释：**

不存在可以将 `"00"` 转换为 `"01"` 的边翻转序列。因此，我们返回 `[-1]`。

**提示：**

- `2 <= n == start.length == target.length <= 105`
- `edges.length == n - 1`
- `edges[i] = [ai, bi]`
- `0 <= ai, bi < n`
- `start[i]` 是 `'0'` 或 `'1'`。
- `target[i]` 是 `'0'` 或 `'1'`。
- 输入数据保证 `edges` 构成一棵有效的树。

## English Statement

You are given an **undirected tree** with `n` nodes, numbered from 0 to `n - 1`. It is represented by a 2D integer array `edges`​​​​​​​ of length `n - 1`, where `edges[i] = [ai, bi]` indicates that there is an edge between nodes `ai` and `bi` in the tree.

You are also given two **binary** strings `start` and `target` of length `n`. For each node `x`, `start[x]` is its initial color and `target[x]` is its desired color.

In one operation, you may pick an edge with index `i` and **toggle** both of its endpoints. That is, if the edge is `[u, v]`, then the colors of nodes `u` and `v` **each** flip from `'0'` to `'1'` or from `'1'` to `'0'`.

Return an array of edge indices whose operations transform `start` into `target`. Among all valid sequences with **minimum possible length**, return the edge indices in **increasing**​​​​​​​ order.

If it is impossible to transform `start` into `target`, return an array containing a single element equal to -1.

**Example 1:**

**![](https://assets.leetcode.com/uploads/2025/12/18/example1.png)​​​​​​​**

**Input:** n = 3, edges = \[\[0,1\],\[1,2\]\], start = "010", target = "100"

**Output:** \[0\]

**Explanation:**

Toggle edge with index 0, which flips nodes 0 and 1.  
 ​​​​​​​The string changes from `"010"` to `"100"`, matching the target.

**Example 2:**

**![](https://assets.leetcode.com/uploads/2025/12/18/example2.png)**

**Input:** n = 7, edges = \[\[0,1\],\[1,2\],\[2,3\],\[3,4\],\[3,5\],\[1,6\]\], start = "0011000", target = "0010001"

**Output:** \[1,2,5\]

**Explanation:**

- Toggle edge with index 1, which flips nodes 1 and 2.
- Toggle edge with index 2, which flips nodes 2 and 3.
- Toggle edge with index 5, which flips nodes 1 and 6.

After these operations, the resulting string becomes `"0010001"`, which matches the target.

**Example 3:**

**![](https://assets.leetcode.com/uploads/2025/12/18/example3.png)​​​​​​​**

**Input:** n = 2, edges = \[\[0,1\]\], start = "00", target = "01"

**Output:** \[-1\]

**Explanation:**

There is no sequence of edge toggles that transforms `"00"` into `"01"`. Therefore, we return `[-1]`.

**Constraints:**

- `2 <= n == start.length == target.length <= 105`
- `edges.length == n - 1`
- `edges[i] = [ai, bi]`
- `0 <= ai, bi < n`
- `start[i]` is either `'0'` or `'1'`.
- `target[i]` is either `'0'` or `'1'`.
- The input is generated such that `edges` represents a valid tree.

## Hints

- Use a depth-first search (DFS).
- Root the tree at any node. Traverse the tree, keeping track of flips applied from the parent to the subtree.
- After processing a child subtree, determine whether the current node still needs to be flipped to match the target. If a flip is needed, record the corresponding edge.
- Collect all flipped edges; if the transformation is impossible, return `[-1]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumFlips(self, n: int, edges: List[List[int]], start: str, target: str) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> minimumFlips(int n, vector<vector<int>>& edges, string start, string target) {
        
    }
};
```
