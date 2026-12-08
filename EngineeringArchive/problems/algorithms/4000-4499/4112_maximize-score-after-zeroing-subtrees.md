---
id: "4112"
slug: "maximize-score-after-zeroing-subtrees"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 68.08199121522694
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-score-after-zeroing-subtrees/"
leetcode_com_url: "https://leetcode.com/problems/maximize-score-after-zeroing-subtrees/"
---

# 4112. 将子树置零后的最大得分 / Maximize Score After Zeroing Subtrees

## 中文题目

给你一个长度为 `n` 的整数数组 `parent`，表示一棵节点编号从 0 到 `n - 1` 的有根树，其中 `parent[i]` 表示节点 `i` 的父节点。树的根节点为节点 0，因此 `parent[0] = -1`。

另给你两个长度均为 `n` 的整数数组 `op` 和 `score`，其中 `op[i]` 决定节点 `i` 允许执行的操作，`score[i]` 表示该节点的分数。

你需要按照以下规则处理每个 **非叶节点** `i`：

- 如果 `op[i] = 0`，你可以选择节点 `i` 的 **至多** 一个子节点，并将以该子节点为根的 **子树** 中所有节点的分数设为 0。
- 如果 `op[i] = 1`，你必须选择节点 `i` 的 **恰好** 一个子节点，并将以该子节点为根的子树中所有节点的分数设为 0。

每个非叶节点都必须恰好处理一次。你可以按任意顺序处理这些节点。

返回执行这些操作后，所有节点分数之和的 **最大可能值**。

**叶节点** 是没有子节点的节点。

以某个节点为根的 **子树** 由该节点及其所有后代节点组成。

**示例 1：**

![](https://pic.leetcode.cn/1794630276-Yulmik-1000061694.gif)​​​​​​​

**输入：** parent = \[-1,0,0,0,1,2,3,3\], op = \[1,1,0,0,1,1,0,1\], score = \[5,6,1,2,3,2,3,-3\]

**输出：** 16

**解释：**

一种最优方案是按以下顺序处理节点：

- 节点 4、5、6 和 7**：**它们都是叶节点，因此不对它们执行任何操作。
- 节点 1**：**由于 `op[1] = 1`，我们必须选择它的一个子节点。选择节点 4，将以它为根的子树中所有节点（节点 4）的分数设为 0。
- 节点 2：由于 `op[2] = 0`，我们可以选择一个子节点，也可以不执行任何操作。对于该节点，我们不执行任何操作。
- 节点 3：由于 `op[3] = 0`，我们可以选择一个子节点，也可以不执行任何操作。选择节点 7，将以它为根的子树中所有节点（节点 7）的分数设为 0。
- 节点 0：由于 `op[0] = 1`，我们必须选择它的一个子节点。选择节点 2，将以它为根的子树中所有节点（节点 2 和 5）的分数设为 0。

执行这些操作后，各节点的分数为 `[5, 6, 0, 2, 0, 0, 3, 0]`，总和为 16。

不存在能够得到更大分数总和的合法操作序列。因此，答案为 16。

**示例 2：**

![](https://pic.leetcode.cn/1794630276-FcQkDj-1000061692.png)​​​​​​​

**输入：** parent = \[-1,0,0\], op = \[0,0,0\], score = \[1,2,3\]

**输出：** 6

**解释：**

- 我们只需要处理节点 0，因为节点 1 和节点 2 都是叶节点。
- 由于 `op[0] = 0`，我们可以选择不执行任何操作。
- 因此，所有节点的分数都得以保留，得到的最大分数总和为 6。

**示例 3：**

![](https://pic.leetcode.cn/1794630276-xLiVcP-1000061693.png)​​​​​​​

**输入：** parent = \[-1\], op = \[1\], score = \[-10\]

**输出：** -10

**解释：**

- 树中唯一的节点是叶节点，因此无法对任何节点执行操作。
- 因此，最大分数总和为 -10。

**提示：**

- `1 <= n <= 105`
- `n == parent.length == op.length == score.length`
- `parent[0] == -1`
- 对于所有 `i` 在 `[1, n - 1]` 范围内，均有 `0 <= parent[i] <= n - 1`
- `0 <= op[i] <= 1`
- `-104 <= score[i] <= 104`
- 输入保证数组 `parent` 表示一棵以节点 0 为根的合法树。

## English Statement

You are given an integer array `parent` of length `n` representing a rooted tree with nodes labeled from 0 to `n - 1`, where `parent[i]` denotes the parent of node `i`. The tree is rooted at node 0, so `parent[0] = -1`.

You are also given two integer arrays `op` and `score`, both of length `n`, where `op[i]` determines the operation allowed at node `i`, and `score[i]` represents its score.

You need to process each **non-leaf** node `i` according to the following rules:

- If `op[i] = 0`, you can choose **at most** one child of node `i` and set the scores of all nodes in that child's subtree to 0.
- If `op[i] = 1`, you must choose **exactly** one child of node `i` and set the scores of all nodes in that child's subtree to 0.

Each non-leaf node must be processed exactly once. You may process the nodes in any order.

Return the **maximum possible sum** of the scores after performing the operations.

**Example 1:**

![](https://assets.leetcode.com/uploads/2026/10/10/ex1_ok.gif)​​​​​​​

**Input:** parent = \[-1,0,0,0,1,2,3,3\], op = \[1,1,0,0,1,1,0,1\], score = \[5,6,1,2,3,2,3,-3\]

**Output:** 16

**Explanation:**

One optimal way is to process the nodes in the following order:

- Nodes 4, 5, 6, and 7**:** They are leaf nodes, so no operations are performed on them.
- Node 1**:** Since `op[1] = 1`, we must select one of its children. Choose node 4, setting the scores of all nodes in its subtree (node 4) to 0.
- Node 2: Since `op[2] = 0`, we may choose a child or do nothing. For this node, we do nothing.
- Node 3: Since `op[3] = 0`, we may choose a child or do nothing. Choose node 7, setting the scores of all nodes in its subtree (node 7) to 0.
- Node 0: Since `op[0] = 1`, we must select one of its children. Choose node 2, setting the scores of all nodes in its subtree (nodes 2 and 5) to 0.

After performing these operations, the scores are `[5, 6, 0, 2, 0, 0, 3, 0]`, giving a total sum of 16.

No valid sequence of operations can produce a larger sum. Therefore, the answer is 16.

**Example 2:**

![](https://assets.leetcode.com/uploads/2026/10/07/ex2_fix.png)​​​​​​​

**Input:** parent = \[-1,0,0\], op = \[0,0,0\], score = \[1,2,3\]

**Output:** 6

**Explanation:**

- We only need to process node 0, since node 1 and node 2 are leaves.
- Since `op[0] = 0`, we can choose to do nothing.
- Therefore, all scores are preserved, giving the maximum possible sum of 6.

**Example 3:**

![](https://assets.leetcode.com/uploads/2026/10/07/ex3.png)​​​​​​​

**Input:** parent = \[-1\], op = \[1\], score = \[-10\]

**Output:** -10

**Explanation:**

- The only node in the tree is a leaf, so we can't process any node.
- Therefore, the maximum possible score sum is -10.

**Constraints:**

- `1 <= n <= 105`
- `n == parent.length == op.length == score.length`
- `parent[0] == -1`
- `0 <= parent[i] <= n - 1` for all `i` in `[1, n - 1]`
- `0 <= op[i] <= 1`
- `-104 <= score[i] <= 104`
- The input is generated such that the array `parent` represents a valid tree rooted at node 0.

## Hints

- Process each node after its children. Let `dp[u]` be the best score the subtree rooted at `u` can contribute if no ancestor zeros it. For a leaf, `dp[u] = score[u]`.
- Start with `score[u]` plus the sum of the children's contributions. Zeroing the subtree of child `v` subtracts `dp[v]` from that total. Which child would you choose?
- If the operation is required, subtract the smallest child contribution. If it is optional, subtract that contribution only when it is negative. The answer is `dp[0]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxScore(self, parent: list[int], op: list[int], score: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxScore(vector<int>& parent, vector<int>& op, vector<int>& score) {
        
    }
};
```
