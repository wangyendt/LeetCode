---
id: "3939"
slug: "count-non-adjacent-subsets-in-a-rooted-tree"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","array","dynamic-programming"]
ac_rate: 63.300678221552374
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-non-adjacent-subsets-in-a-rooted-tree/"
leetcode_com_url: "https://leetcode.com/problems/count-non-adjacent-subsets-in-a-rooted-tree/"
---

# 3939. 统计有根树中不相邻子集的数目 / Count Non Adjacent Subsets in a Rooted Tree

## 中文题目

给你一棵有 `n` 个节点的有根树，节点编号从 0 到 `n - 1` ，由一个长度为 `n` 的整数数组 `parent` 表示，其中：

- `parent[0] = -1` （节点 0 是根节点）。
- 对于每个 `1 <= i < n` ，`parent[i]` 是节点 `i` 的父节点（`0 <= parent[i] < i`）。

另外给你一个长度为 `n` 的整数数组 `nums` ，其中 `nums[i]` 是节点 `i` 的值，以及一个整数 `k`。

如果节点的一个非空子集满足以下条件，则称为 **有效** 子集：

- 所选节点的值之 **和** 可以被 `k` **整除** 。
- 所选节点中没有 **两** 个节点在树中是 **相邻** 的（即没有节点及其直接父节点同时包含在子集中）。

返回有效子集的数量对 `109 + 7` 取余的结果。

**示例 1：**

**输入：** parent = \[-1,0,1\], nums = \[1,2,3\], k = 3

**输出：** 1

**解释：**

**![](https://assets.leetcode.com/uploads/2025/07/17/image1.png)**

唯一有效的子集是 `{2}` 。它包含值为 3 的节点 2，可以被 3 整除。

**示例 2：**

**输入：** parent = \[-1,0,0,0\], nums = \[2,1,2,1\], k = 3

**输出：** 2

**解释：**

**![](https://assets.leetcode.com/uploads/2025/07/17/image2.png)**

有效的子集有：

- `{1, 2}`：节点 1 和 2 都是节点 0 的子节点，且彼此不直接相连。它们的值之和为 `1 + 2 = 3` ，可以被 3 整除。
- `{2, 3}`：节点 2 和 3 也不相邻。它们的值之和为 `2 + 1 = 3` ，可以被 3 整除。

没有其他子集同时满足两个条件。因此，答案是 2 。

**提示：**

- `n == parent.length == nums.length`
- `1 <= n <= 1000`
- `parent[0] == -1`
- 对于所有的 `1 <= i < n`：

  - `0 <= parent[i] < i`
- `1 <= nums[i] <= 109`
- `1 <= k <= 100`​​​​​​​`​​​​​​​`
- `parent` 表示一棵有效的有根树。

## English Statement

You are given a rooted tree with `n` nodes labeled from 0 to `n - 1`, represented by an integer array `parent` of length `n`, where:

- `parent[0] = -1` (node 0 is the root).
- For each `1 <= i < n`, `parent[i]` is the parent of node `i` (`0 <= parent[i] < i`).

You are also given an integer array nums of length `n`, where `nums[i]` is the value of node `i`, and an integer `k`.

A non-empty subset of nodes is called **valid** if:

- The **sum** of the values of the selected nodes is **divisible** by `k`.
- No **two** selected nodes are **adjacent** in the tree (no node and its direct parent are both included in the subset).

Return the number of valid subsets modulo `109 + 7`.

**Example 1:**

**Input:** parent = \[-1,0,1\], nums = \[1,2,3\], k = 3

**Output:** 1

**Explanation:**

**![](https://assets.leetcode.com/uploads/2025/07/17/image1.png)​​​​​​​**

The only valid subset is `{2}`. It contains node 2 with value 3, which is divisible by 3.

**Example 2:**

**Input:** parent = \[-1,0,0,0\], nums = \[2,1,2,1\], k = 3

**Output:** 2

**Explanation:**

**![](https://assets.leetcode.com/uploads/2025/07/17/image2.png)​​​​​​​**​​​​​​​

The valid subsets are:

- `{1, 2}`: Nodes 1 and 2 are both children of node 0 and not directly connected to each other. Their values sum to `1 + 2 = 3`, which is divisible by 3.
- `{2, 3}`: Nodes 2 and 3 are also non-adjacent. Their values sum to `2 + 1 = 3`, which is divisible by 3.

No other subset satisfies both conditions. Therefore, the answer is 2.

**Constraints:**

- `n == parent.length == nums.length`
- `1 <= n <= 1000`
- `parent[0] == -1`
- For all `1 <= i < n`:

  - `0 <= parent[i] < i`
- `1 <= nums[i] <= 109`
- `1 <= k <= 100`​​​​​​​​​​​​​​`​​​​​​​`
- `parent` describes a valid rooted tree.

## Hints

- Use tree DP. Let `dp0[u][r]` mean node `u` is not selected, and `dp1[u][r]` mean node `u` is selected, with subtree sum modulo `k` equal to `r`.
- Initialize `dp0[u][0] = 1` and `dp1[u][nums[u] % k] = 1`. When merging child `v`: if `u` is selected, merge only with `dp0[v]`; otherwise merge with `dp0[v] + dp1[v]`.
- Finally return `dp0[0][0] + dp1[0][0] - 1`, subtracting the empty subset.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countValidSubsets(self, parent: List[int], nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countValidSubsets(vector<int>& parent, vector<int>& nums, int k) {
        
    }
};
```
