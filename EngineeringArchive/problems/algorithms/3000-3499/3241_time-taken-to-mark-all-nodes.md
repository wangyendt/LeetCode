---
id: "3241"
slug: "time-taken-to-mark-all-nodes"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","graph","dynamic-programming","dp-on-trees"]
ac_rate: 37.65432098765432
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/time-taken-to-mark-all-nodes/"
leetcode_com_url: "https://leetcode.com/problems/time-taken-to-mark-all-nodes/"
---

# 3241. 标记所有节点需要的时间 / Time Taken to Mark All Nodes

## 中文题目

给你一棵 **无向** 树，树中节点从 `0` 到 `n - 1` 编号。同时给你一个长度为 `n - 1` 的二维整数数组 `edges` ，其中 `edges[i] = [ui, vi]` 表示节点 `ui` 和 `vi` 在树中有一条边。

一开始，**所有** 节点都 **未标记** 。对于节点 `i` ：

- 当 `i` 是奇数时，如果时刻 `x - 1` 该节点有 **至少** 一个相邻节点已经被标记了，那么节点 `i` 会在时刻 `x` 被标记。
- 当 `i` 是偶数时，如果时刻 `x - 2` 该节点有 **至少** 一个相邻节点已经被标记了，那么节点 `i` 会在时刻 `x` 被标记。

请你返回一个数组 `times` ，表示如果你在时刻 `t = 0` 标记节点 `i` ，那么时刻 `times[i]` 时，树中所有节点都会被标记。

请注意，每个 `times[i]` 的答案都是独立的，即当你标记节点 `i` 时，所有其他节点都未标记。

**示例 1：**

**输入：**edges = \[\[0,1\],\[0,2\]\]

**输出：**\[2,4,3\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/06/01/screenshot-2024-06-02-122236.png)

- 对于 `i = 0` ：

  - 节点 1 在时刻 `t = 1` 被标记，节点 2 在时刻 `t = 2` 被标记。
- 对于 `i = 1` ：

  - 节点 0 在时刻 `t = 2` 被标记，节点 2 在时刻 `t = 4` 被标记。
- 对于 `i = 2` ：

  - 节点 0 在时刻 `t = 2` 被标记，节点 1 在时刻 `t = 3` 被标记。

**示例 2：**

**输入：**edges = \[\[0,1\]\]

**输出：**\[1,2\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/06/01/screenshot-2024-06-02-122249.png)

- 对于 `i = 0` ：

  - 节点 1 在时刻 `t = 1` 被标记。
- 对于 `i = 1` ：

  - 节点 0 在时刻 `t = 2` 被标记。

**示例 3：**

**输入：**edges = \[\[2,4\],\[0,1\],\[2,3\],\[0,2\]\]

**输出：**\[4,6,3,5,5\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/06/03/screenshot-2024-06-03-210550.png)

**提示：**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i].length == 2`
- `0 <= edges[i][0], edges[i][1] <= n - 1`
- 输入保证 `edges` 表示一棵合法的树。

## English Statement

There exists an **undirected** tree with `n` nodes numbered `0` to `n - 1`. You are given a 2D integer array `edges` of length `n - 1`, where `edges[i] = [ui, vi]` indicates that there is an edge between nodes `ui` and `vi` in the tree.

Initially, **all** nodes are **unmarked**. For each node `i`:

- If `i` is odd, the node will get marked at time `x` if there is **at least** one node *adjacent* to it which was marked at time `x - 1`.
- If `i` is even, the node will get marked at time `x` if there is **at least** one node *adjacent* to it which was marked at time `x - 2`.

Return an array `times` where `times[i]` is the time when all nodes get marked in the tree, if you mark node `i` at time `t = 0`.

**Note** that the answer for each `times[i]` is **independent**, i.e. when you mark node `i` all other nodes are *unmarked*.

**Example 1:**

**Input:** edges = \[\[0,1\],\[0,2\]\]

**Output:** \[2,4,3\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/06/01/screenshot-2024-06-02-122236.png)

- For `i = 0`:

  - Node 1 is marked at `t = 1`, and Node 2 at `t = 2`.
- For `i = 1`:

  - Node 0 is marked at `t = 2`, and Node 2 at `t = 4`.
- For `i = 2`:

  - Node 0 is marked at `t = 2`, and Node 1 at `t = 3`.

**Example 2:**

**Input:** edges = \[\[0,1\]\]

**Output:** \[1,2\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/06/01/screenshot-2024-06-02-122249.png)

- For `i = 0`:

  - Node 1 is marked at `t = 1`.
- For `i = 1`:

  - Node 0 is marked at `t = 2`.

**Example 3:**

**Input:** edges = \[\[2,4\],\[0,1\],\[2,3\],\[0,2\]\]

**Output:** \[4,6,3,5,5\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/06/03/screenshot-2024-06-03-210550.png)

**Constraints:**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i].length == 2`
- `0 <= edges[i][0], edges[i][1] <= n - 1`
- The input is generated such that `edges` represents a valid tree.

## Hints

- Can we use dp on trees?
- Store the two most distant children for each node.
- When re-rooting the tree, keep a variable for distance to the root node.

## Similar Questions

- [树中距离之和](https://leetcode.cn/problems/sum-of-distances-in-tree/) (Hard)
- [树上最大得分和路径](https://leetcode.cn/problems/most-profitable-path-in-a-tree/) (Medium)
- [查找树中最后标记的节点](https://leetcode.cn/problems/find-the-last-marked-nodes-in-tree/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def timeTaken(self, edges: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> timeTaken(vector<vector<int>>& edges) {
        
    }
};
```
