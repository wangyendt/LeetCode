---
id: "3575"
slug: "maximum-good-subtree-score"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","tree","depth-first-search","array","dynamic-programming","bitmask"]
ac_rate: 54.50297366185217
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-good-subtree-score/"
leetcode_com_url: "https://leetcode.com/problems/maximum-good-subtree-score/"
---

# 3575. 最大好子树分数 / Maximum Good Subtree Score

## 中文题目

给你一个根节点为 0 的无向树，包含 `n` 个节点，编号从 0 到 `n - 1`。每个节点 `i` 都有一个整数值 `vals[i]`，其父节点为 `par[i]` 。

从一个节点 **子树** 内选取部分节点，它们的数值组成一个 **子集** ，如果所选数值的十进制表示中，从 0 到 9 每个数字在所有数的数位最多出现一次，那么我们称它是 **好** 子集。

一个好子集的 **分数** 是其节点值的总和。

定义一个长度为 `n` 的数组 `maxScore`，其中 `maxScore[u]` 表示以节点 `u` 为根的子树（包括 `u` 本身及其所有后代）中，好子集的最大可能值总和。

返回 `maxScore` 中所有值的总和。

由于答案可能很大，请将其对 `109 + 7` **取模** 后返回。

数组的 **子集** 是选取数组中元素得到的集合（可能为空）。

**示例 1:**

**输入:** vals = \[2,3\], par = \[-1,0\]

**输出:** 8

**解释:**

![](https://pic.leetcode.cn/1749281526-IiXefp-screenshot-2025-04-29-at-150754.png)

- 以节点 0 为根的子树包括节点 `{0, 1}`。子集 `{2, 3}` 是 好的，因为数字 2 和 3 只出现一次。此子集的分数是 `2 + 3 = 5`。
- 以节点 1 为根的子树只包括节点 `{1}`。子集 `{3}` 是 好的。此子集的分数是 3。
- `maxScore` 数组为 `[5, 3]`，并且 `maxScore` 中所有值的总和是 `5 + 3 = 8`。因此，答案是 8。

**示例 2:**

**输入:** vals = \[1,5,2\], par = \[-1,0,0\]

**输出:** 15

**解释:**

**![](https://pic.leetcode.cn/1749281526-byGNAL-screenshot-2025-04-29-at-151408.png)**

- 以节点 0 为根的子树包括节点 `{0, 1, 2}`。子集 `{1, 5, 2}` 是 好的，因为数字 1、5 和 2 只出现一次。此子集的分数是 `1 + 5 + 2 = 8`。
- 以节点 1 为根的子树只包括节点 `{1}`。子集 `{5}` 是 好的。此子集的分数是 5。
- 以节点 2 为根的子树只包括节点 `{2}`。子集 `{2}` 是 好的。此子集的分数是 2。
- `maxScore` 数组为 `[8, 5, 2]`，并且 `maxScore` 中所有值的总和是 `8 + 5 + 2 = 15`。因此，答案是 15。

**示例 3:**

**输入:** vals = \[34,1,2\], par = \[-1,0,1\]

**输出:** 42

**解释:**

![](https://pic.leetcode.cn/1749281526-aAsfns-screenshot-2025-04-29-at-151747.png)

- 以节点 0 为根的子树包括节点 `{0, 1, 2}`。子集 `{34, 1, 2}` 是 好的，因为数字 3、4、1 和 2 只出现一次。此子集的分数是 `34 + 1 + 2 = 37`。
- 以节点 1 为根的子树包括节点 `{1, 2}`。子集 `{1, 2}` 是 好的，因为数字 1 和 2 只出现一次。此子集的分数是 `1 + 2 = 3`。
- 以节点 2 为根的子树只包括节点 `{2}`。子集 `{2}` 是 好的。此子集的分数是 2。
- `maxScore` 数组为 `[37, 3, 2]`，并且 `maxScore` 中所有值的总和是 `37 + 3 + 2 = 42`。因此，答案是 42。

**示例 4:**

**输入:** vals = \[3,22,5\], par = \[-1,0,1\]

**输出:** 18

**解释:**

- 以节点 0 为根的子树包括节点 `{0, 1, 2}`。子集 `{3, 22, 5}` 不是好子集，因为数字 2 出现两次。子集 `{3, 5}` 是好子集，此子集的分数是 `3 + 5 = 8`。
- 以节点 1 为根的子树包括节点 `{1, 2}`。子集 `{22, 5}` 不是好子集，因为数字 2 出现两次。子集 `{5}` 是好子集，此子集的分数是 5。
- 以节点 2 为根的子树包括 `{2}`。子集 `{5}` 是 好的。此子集的分数是 5。
- `maxScore` 数组为 `[8, 5, 5]`，并且 `maxScore` 中所有值的总和是 `8 + 5 + 5 = 18`。因此，答案是 18。

**提示:**

- `1 <= n == vals.length <= 500`
- `1 <= vals[i] <= 109`
- `par.length == n`
- `par[0] == -1`
- 对于 `[1, n - 1]` 中的每一个 `i` ，都有 `0 <= par[i] < n` 。
- 输入生成保证父数组 `par` 表示一棵有效的树。

## English Statement

You are given an undirected tree rooted at node 0 with `n` nodes numbered from 0 to `n - 1`. Each node `i` has an integer value `vals[i]`, and its parent is given by `par[i]`.

A **subset** of nodes within the **subtree** of a node is called **good** if every digit from 0 to 9 appears **at most** once in the decimal representation of the values of the selected nodes.

The **score** of a good subset is the sum of the values of its nodes.

Define an array `maxScore` of length `n`, where `maxScore[u]` represents the **maximum** possible sum of values of a good subset of nodes that belong to the subtree rooted at node `u`, including `u` itself and all its descendants.

Return the sum of all values in `maxScore`.

Since the answer may be large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** vals = \[2,3\], par = \[-1,0\]

**Output:** 8

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/29/screenshot-2025-04-29-at-150754.png)

- The subtree rooted at node 0 includes nodes `{0, 1}`. The subset `{2, 3}` is good as the digits 2 and 3 appear only once. The score of this subset is `2 + 3 = 5`.
- The subtree rooted at node 1 includes only node `{1}`. The subset `{3}` is good. The score of this subset is 3.
- The `maxScore` array is `[5, 3]`, and the sum of all values in `maxScore` is `5 + 3 = 8`. Thus, the answer is 8.

**Example 2:**

**Input:** vals = \[1,5,2\], par = \[-1,0,0\]

**Output:** 15

**Explanation:**

**![](https://assets.leetcode.com/uploads/2025/04/29/screenshot-2025-04-29-at-151408.png)**

- The subtree rooted at node 0 includes nodes `{0, 1, 2}`. The subset `{1, 5, 2}` is good as the digits 1, 5 and 2 appear only once. The score of this subset is `1 + 5 + 2 = 8`.
- The subtree rooted at node 1 includes only node `{1}`. The subset `{5}` is good. The score of this subset is 5.
- The subtree rooted at node 2 includes only node `{2}`. The subset `{2}` is good. The score of this subset is 2.
- The `maxScore` array is `[8, 5, 2]`, and the sum of all values in `maxScore` is `8 + 5 + 2 = 15`. Thus, the answer is 15.

**Example 3:**

**Input:** vals = \[34,1,2\], par = \[-1,0,1\]

**Output:** 42

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/29/screenshot-2025-04-29-at-151747.png)

- The subtree rooted at node 0 includes nodes `{0, 1, 2}`. The subset `{34, 1, 2}` is good as the digits 3, 4, 1 and 2 appear only once. The score of this subset is `34 + 1 + 2 = 37`.
- The subtree rooted at node 1 includes node `{1, 2}`. The subset `{1, 2}` is good as the digits 1 and 2 appear only once. The score of this subset is `1 + 2 = 3`.
- The subtree rooted at node 2 includes only node `{2}`. The subset `{2}` is good. The score of this subset is 2.
- The `maxScore` array is `[37, 3, 2]`, and the sum of all values in `maxScore` is `37 + 3 + 2 = 42`. Thus, the answer is 42.

**Example 4:**

**Input:** vals = \[3,22,5\], par = \[-1,0,1\]

**Output:** 18

**Explanation:**

- The subtree rooted at node 0 includes nodes `{0, 1, 2}`. The subset `{3, 22, 5}` is not good, as digit 2 appears twice. Therefore, the subset `{3, 5}` is valid. The score of this subset is `3 + 5 = 8`.
- The subtree rooted at node 1 includes nodes `{1, 2}`. The subset `{22, 5}` is not good, as digit 2 appears twice. Therefore, the subset `{5}` is valid. The score of this subset is 5.
- The subtree rooted at node 2 includes `{2}`. The subset `{5}` is good. The score of this subset is 5.
- The `maxScore` array is `[8, 5, 5]`, and the sum of all values in `maxScore` is `8 + 5 + 5 = 18`. Thus, the answer is 18.

**Constraints:**

- `1 <= n == vals.length <= 500`
- `1 <= vals[i] <= 109`
- `par.length == n`
- `par[0] == -1`
- `0 <= par[i] < n` for `i` in `[1, n - 1]`
- The input is generated such that the parent array `par` represents a valid tree.

## Hints

- Use tree dynamic programming.
- Use bits (integer) to represent which digits are used.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def goodSubtreeSum(self, vals: List[int], par: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int goodSubtreeSum(vector<int>& vals, vector<int>& par) {
        
    }
};
```
