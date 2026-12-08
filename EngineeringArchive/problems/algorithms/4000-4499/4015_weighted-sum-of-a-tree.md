---
id: "4015"
slug: "weighted-sum-of-a-tree"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","array"]
ac_rate: 47.822374039282664
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/weighted-sum-of-a-tree/"
leetcode_com_url: "https://leetcode.com/problems/weighted-sum-of-a-tree/"
---

# 4015. 树的加权和 / Weighted Sum of a Tree

## 中文题目

给你一个长度为 `n` 的整数数组 `parent`，它表示一棵根节点编号为 0、节点编号范围为 0 到 `n - 1` 的有根树。

该树以节点 0 为 **根节点**，因此 `parent[0] = -1`。对于每个满足 `1 <= i <= n - 1` 的节点 `i`，`parent[i]` 表示节点 `i` 的父节点。

另给定一个长度为 `n` 的整数数组 `nums`，其中 `nums[i]` 表示节点 `i` 的值。

对于深度为 `d` 的节点 `i`，其 **权重** 定义为 `nums[i] * (h - d + 1)`，其中 `h` 表示树的高度。

返回树中所有节点的 **权重之和** 。

节点的 **深度** 定义为从根节点到该节点的路径上包含的节点数量，其中根节点的深度为 1。

树的 **高度** 定义为所有节点深度的最大值。

**示例 1：**

![](https://assets.leetcode.com/uploads/2026/06/09/t1.png)

**输入：** parent = \[-1,0,0,0,2,2\], nums = \[5,2,3,1,4,6\]

**输出：** 37

**解释：**

该树的高度为 3。

| 节点 | `nums[i]` | 深度（`d`） | 权重 |
| --- | --- | --- | --- |
| 0 | 5 | 1 | `5 * (3 - 1 + 1) = 15` |
| 1 | 2 | 2 | `2 * (3 - 2 + 1) = 4` |
| 2 | 3 | 2 | `3 * (3 - 2 + 1) = 6` |
| 3 | 1 | 2 | `1 * (3 - 2 + 1) = 2` |
| 4 | 4 | 3 | `4 * (3 - 3 + 1) = 4` |
| 5 | 6 | 3 | `6 * (3 - 3 + 1) = 6` |

所有节点的权重之和为 `15 + 4 + 6 + 2 + 4 + 6 = 37`。

**示例 2：**

![](https://assets.leetcode.com/uploads/2026/06/09/t2.png)

**输入：** parent = \[-1,0,1,2\], nums = \[1,2,3,4\]

**输出：** 20

**解释：**

该树的高度为 4。

| 节点 | `nums[i]` | 深度（`d`） | 权重 |
| --- | --- | --- | --- |
| 0 | 1 | 1 | `1 * (4 - 1 + 1) = 4` |
| 1 | 2 | 2 | `2 * (4 - 2 + 1) = 6` |
| 2 | 3 | 3 | `3 * (4 - 3 + 1) = 6` |
| 3 | 4 | 4 | `4 * (4 - 4 + 1) = 4` |

所有节点的权重之和为 `4 + 6 + 6 + 4 = 20`。

**提示：**

- `1 <= n <= 105`
- `n == parent.length == nums.length`
- `parent[0] == -1`
- 对于所有 `i`，其中 `i` 位于 `[1, n - 1]`，均有 `0 <= parent[i] <= n - 1`
- `1 <= nums[i] <= 106`
- 保证输入数组 `parent` 表示一棵以节点 0 为根节点的有效树。

## English Statement

You are given an integer array `parent` of length `n` representing a rooted tree with nodes labeled from 0 to `n - 1`.

The tree is **rooted** at node 0, so `parent[0] = -1`. For each node `i` where `1 <= i <= n - 1`, `parent[i]` denotes the parent of node `i`.

You are also given an integer array `nums` of length `n`, where `nums[i]` denotes the value of node `i`.

The weight of a node `i` at depth `d` is `nums[i] * (h - d + 1)`, where `h` is the height of the tree.

Return the **sum** of the weights of all nodes in the tree.

The **depth** of a node is the number of nodes on the path from the root to that node, inclusive, with the root having depth 1.

The **height** of the tree is the maximum depth among all nodes in the tree.

**Example 1:**

![](https://assets.leetcode.com/uploads/2026/06/09/t1.png)​​​​​​​

**Input:** parent = \[-1,0,0,0,2,2\], nums = \[5,2,3,1,4,6\]

**Output:** 37

**Explanation:**

The height of the tree is 3.

| Node | `nums[i]` | Depth (`d`) | Weight |
| --- | --- | --- | --- |
| 0 | 5 | 1 | `5 * (3 - 1 + 1) = 15` |
| 1 | 2 | 2 | `2 * (3 - 2 + 1) = 4` |
| 2 | 3 | 2 | `3 * (3 - 2 + 1) = 6` |
| 3 | 1 | 2 | `1 * (3 - 2 + 1) = 2` |
| 4 | 4 | 3 | `4 * (3 - 3 + 1) = 4` |
| 5 | 6 | 3 | `6 * (3 - 3 + 1) = 6` |

The sum of all node weights is `15 + 4 + 6 + 2 + 4 + 6 = 37`.

**Example 2:**

![](https://assets.leetcode.com/uploads/2026/06/09/t2.png)​​​​​​​​​​​​​​

**Input:** parent = \[-1,0,1,2\], nums = \[1,2,3,4\]

**Output:** 20

**Explanation:**

The height of the tree is 4.

| Node | `nums[i]` | Depth (`d`) | Weight |
| --- | --- | --- | --- |
| 0 | 1 | 1 | `1 * (4 - 1 + 1) = 4` |
| 1 | 2 | 2 | `2 * (4 - 2 + 1) = 6` |
| 2 | 3 | 3 | `3 * (4 - 3 + 1) = 6` |
| 3 | 4 | 4 | `4 * (4 - 4 + 1) = 4` |

The sum of all node weights is `4 + 6 + 6 + 4 = 20`.

**Constraints:**

- `1 <= n <= 105`
- `n == parent.length == nums.length`
- `parent[0] == -1`
- `0 <= parent[i] <= n - 1` for all `i` in `[1, n - 1]`
- `1 <= nums[i] <= 106`
- The input is generated such that the array `parent` represents a valid tree rooted at node 0.

## Hints

- Build the tree and traverse it from the root to determine the depth of every node and the height `h`.
- Once `h` is known, calculate and sum `nums[i] * (h - depth[i] + 1)` for every node `i`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def weightedSum(self, parent: list[int], nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long weightedSum(vector<int>& parent, vector<int>& nums) {
        
    }
};
```
