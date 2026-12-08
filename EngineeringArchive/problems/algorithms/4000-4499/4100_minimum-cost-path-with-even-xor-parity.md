---
id: "4100"
slug: "minimum-cost-path-with-even-xor-parity"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","tree","depth-first-search","array","dynamic-programming"]
ac_rate: 64.80263157894737
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-path-with-even-xor-parity/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-path-with-even-xor-parity/"
---

# 4100. 平衡异或路径的最小开销 / Minimum Cost Path With Even XOR Parity

## 中文题目

给你一棵含有 `n` 个节点的树，节点编号从 0 到 `n - 1`，用一个二维整数数组 `edges` 表示。`edges[i] = [ui, vi, ci]` 表示节点 `ui` 和 `vi` 之间的一条边，其开销为 `ci`。

同时给你一个长度为 `n` 的整数数组 `values`，其中 `values[i]` 是节点 `i` 的值。

如果两个 **不同** 节点之间的路径上所有节点（包括两个端点）的值的按位异或结果在二进制表示中含有 **偶数** 个置位，则称该路径为 **平衡异或** 路径。

一条路径的 **开销** 是其所有边开销的总和。

返回一条平衡异或路径的 **最小开销** 。如果不存在这样的路径，返回 -1。

**置位** 是指一个数字的二进制表示中值为 1 的位。数字 0 含有零个置位。

**示例 1：**

![](https://assets.leetcode.com/uploads/2026/08/31/4763e1ffdrawio.png)

**输入：** edges = \[\[0,1,4\],\[0,2,6\],\[0,3,3\],\[3,4,5\]\], values = \[3,1,7,1,3\]

**输出：** 7

**解释：**

| 平衡异或路径 | 异或值 | 总开销 |
| --- | --- | --- |
| `1 - 0 - 2` | `1 XOR 3 XOR 7 = 5` | `4 + 6 = 10` |
| `1 - 0 - 3` | `1 XOR 3 XOR 1 = 3` | `4 + 3 = 7` |
| `1 - 0 - 3 - 4` | `1 XOR 3 XOR 1 XOR 3 = 0` | `4 + 3 + 5 = 12` |
| `2 - 0 - 3` | `7 XOR 3 XOR 1 = 5` | `6 + 3 = 9` |
| `2 - 0 - 3 - 4` | `7 XOR 3 XOR 1 XOR 3 = 6` | `6 + 3 + 5 = 14` |

最小开销为 7，由路径 `1 - 0 - 3` 达成。因此，答案为 7。

**示例 2：**

![](https://assets.leetcode.com/uploads/2026/08/31/4763e2drawio.png)

**输入：** edges = \[\[0,1,5\],\[1,2,10\]\], values = \[1,7,3\]

**输出：** 5

**解释：**

| 平衡异或路径 | 异或值 | 总开销 |
| --- | --- | --- |
| `0 - 1` | `1 XOR 7 = 6` | `5` |
| `0 - 1 - 2` | `1 XOR 7 XOR 3 = 5` | `5 + 10 = 15` |

最小开销为 5，由路径 `0 - 1` 达成。因此，答案为 5。

**示例 3：**

![](https://assets.leetcode.com/uploads/2026/08/31/4743e3drawio.png)

**输入：** edges = \[\[0,1,5\],\[0,2,7\],\[0,3,9\]\], values = \[1,3,5,9\]

**输出：** -1

**解释：**

- 任意两个不同节点之间的路径异或值在二进制下都含有奇数个置位。
- 因此，不存在平衡异或路径，所以答案为 -1。

**提示：**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] = [ui, vi, ci]`

  - `0 <= ui, vi <= n - 1`
  - `1 <= ci <= 109`
- `values.length == n`
- `1 <= values[i] <= 109`
- `edges` 表示一棵合法的树。

## English Statement

You are given a tree with `n` nodes numbered from 0 to `n - 1`, represented by a 2D integer array `edges`. Each `edges[i] = [ui, vi, ci]` represents an edge between nodes `ui` and `vi` with cost `ci`.

You are also given an integer array `values` of length `n`, where `values[i]` is the value of node `i`.

A path between two **distinct** nodes is **Balanced-XOR** if the bitwise XOR of the values of all nodes on the path, including both endpoints, has an **even** number of set bits.

The **cost** of a path is the sum of its edge costs.

Return the **minimum cost** of a Balanced-XOR path. If no such path exists, return -1.

The number 0 has zero set bits.

**Example 1:**

![](https://assets.leetcode.com/uploads/2026/08/31/4763e1ffdrawio.png)

**Input:** edges = \[\[0,1,4\],\[0,2,6\],\[0,3,3\],\[3,4,5\]\], values = \[3,1,7,1,3\]

**Output:** 7

**Explanation:**

| Balanced-XOR Path | XOR Value | Total Cost |
| --- | --- | --- |
| `1 - 0 - 2` | `1 XOR 3 XOR 7 = 5` | `4 + 6 = 10` |
| `1 - 0 - 3` | `1 XOR 3 XOR 1 = 3` | `4 + 3 = 7` |
| `1 - 0 - 3 - 4` | `1 XOR 3 XOR 1 XOR 3 = 0` | `4 + 3 + 5 = 12` |
| `2 - 0 - 3` | `7 XOR 3 XOR 1 = 5` | `6 + 3 = 9` |
| `2 - 0 - 3 - 4` | `7 XOR 3 XOR 1 XOR 3 = 6` | `6 + 3 + 5 = 14` |

The minimum cost is 7, achieved by the path `1 - 0 - 3`. Thus, the answer is 7.

**Example 2:**

![](https://assets.leetcode.com/uploads/2026/08/31/4763e2drawio.png)

**Input:** edges = \[\[0,1,5\],\[1,2,10\]\], values = \[1,7,3\]

**Output:** 5

**Explanation:**

| Balanced-XOR Path | XOR Value | Total Cost |
| --- | --- | --- |
| `0 - 1` | `1 XOR 7 = 6` | `5` |
| `0 - 1 - 2` | `1 XOR 7 XOR 3 = 5` | `5 + 10 = 15` |

The minimum cost is 5, achieved by the path `0 - 1`. Thus, the answer is 5.

**Example 3:**

![](https://assets.leetcode.com/uploads/2026/08/31/4743e3drawio.png)

**Input:** edges = \[\[0,1,5\],\[0,2,7\],\[0,3,9\]\], values = \[1,3,5,9\]

**Output:** -1

**Explanation:**

- Every path between two distinct nodes has an XOR value with an odd number of set bits.
- Therefore, no Balanced-XOR path exists, so the answer is -1.

**Constraints:**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] = [ui, vi, ci​​​​​​​]`

  - `0 <= ui, vi <= n - 1`
  - `1 <= ci <= 109`
- `values.length == n`
- `1 <= values[i] <= 109`
- `edges` represents a valid tree.

## Hints

- **1a (Tree DP)**: Replace each node value with the parity of its set-bit count. The original condition becomes requiring the XOR of these parities along the path to be zero.
- **1b (Tree DP)**: For each node, maintain the minimum cost of a downward path starting there for each possible parity, including the starting node. Initialize its single-node path with cost zero.
- **1c (Tree DP)**: Process children one at a time. Matching parities between an already processed path from the current node and a downward path from a child give a balanced path after adding the connecting edge. Combine before updating the current node's states to avoid reusing a child.
- **2a (Local Paths)**: Replace each value with its set-bit parity. An edge alone is balanced exactly when its endpoint parities agree.
- **2b (Local Paths)**: If a balanced path has no such edge, its parities alternate and it contains a three-node subpath with parities `1, 0, 1`. Since edge costs are positive, an optimal path needs at most two edges.
- **2c (Local Paths)**: Check all balanced edges. For each node of parity zero, also consider the sum of its two cheapest incident edges leading to distinct neighbors of parity one.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minActivationCost(self, edges: list[list[int]], values: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minActivationCost(vector<vector<int>>& edges, vector<int>& values) {
        
    }
};
```
