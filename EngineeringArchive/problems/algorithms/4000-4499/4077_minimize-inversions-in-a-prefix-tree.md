---
id: "4077"
slug: "minimize-inversions-in-a-prefix-tree"
difficulty: "Hard"
category: "Algorithms"
tags: []
ac_rate: 51.32336018411968
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimize-inversions-in-a-prefix-tree/"
leetcode_com_url: "https://leetcode.com/problems/minimize-inversions-in-a-prefix-tree/"
---

# 4077. 前缀树中的最小逆序对数目 / Minimize Inversions in a Prefix Tree

## 中文题目

给你一个包含 `n` 个 **互不相同** 字符串的数组 `words`，这些字符串仅由从 `'a'` 到 `'j'` 的小写英文字母组成。另给你一个整数数组 `target`，其中每个从 0 到 `n - 1` 的下标都恰好出现一次。

利用 `words` 构建一棵 **前缀树** ：

- 根节点表示空字符串 `""`。
- 每个其他节点表示单词中一个不同的非空前缀。一个节点的父节点是通过移除其最后一个字符后得到的前缀。
- 表示完整单词 `words[i]` 的节点被标记为下标 `i`。被标记的节点也可以拥有子节点。

你可以 **独立地** 选择 **每个节点** 内子节点的访问顺序。但不能改变哪个节点是子节点的父节点。

从根节点开始遍历前缀树。在访问一个节点时，若该节点被标记，则先记录它的下标。然后按照选定的顺序访问它的子节点，在移动到下一个子节点之前，先完成对当前子节点树的遍历。这是一种 **先序遍历** 。

记录标记的下标构成一个长度为 `n` 的数组 `traversal`。设 `pos[i]` 为下标 `i` 在 `target` 中的位置。

一个 **逆序对** 是一对位置 `(a, b)`，满足 `0 <= a < b < n` 且 `pos[traversal[a]] > pos[traversal[b]]`。

返回在所有子节点顺序的选择下，**可能达到的最小逆序对数量**。

字符串的 **前缀** 是指通过从该字符串的末尾移除零个或多个字符而获得的字符串。

**示例 1：**

![](https://assets.leetcode.com/uploads/2026/03/04/screenshot-2026-03-04-at-55332pm.png)

**输入：** words = \["bad","bag","fig","fed"\], target = \[3,1,0,2\]

**输出：** 2

**解释：**

先访问根节点的 `"f"` 子节点，然后再访问 `"b"` 子节点。在 `"f"` 分支内部，先访问 `"fed"` 再访问 `"fig"`。在 `"b"` 分支内部，先访问 `"bag"` 再访问 `"bad"`。

这将产生 `traversal = [3,2,1,0]`：

| 遍历位置 | 单词下标 | 单词 | 在 target 中的位置 |
| --- | --- | --- | --- |
| 0 | 3 | `"fed"` | 0 |
| 1 | 2 | `"fig"` | 3 |
| 2 | 1 | `"bag"` | 1 |
| 3 | 0 | `"bad"` | 2 |

在 `target` 中的位置分别为 `[0,3,1,2]`。逆序对是 **遍历位置** 的对 `(1,2)` 和 `(1,3)`，因为 `3 > 1` 且 `3 > 2`。

没有任何子节点排序可以产生少于 2 个的逆序对。

**示例 2：**

**输入：** words = \["ab","ac","ba","bc"\], target = \[0,3,1,2\]

**输出：** 1

**解释：**

先访问根节点的 `"a"` 子节点，然后再访问 `"b"` 子节点。在这些分支内部，先访问 `"ab"` 再访问 `"ac"`，以及先访问 `"bc"` 再访问 `"ba"`。

这将产生 `traversal = [0,1,3,2]`：

| 遍历位置 | 单词下标 | 单词 | 在 target 中的位置 |
| --- | --- | --- | --- |
| 0 | 0 | `"ab"` | 0 |
| 1 | 1 | `"ac"` | 2 |
| 2 | 3 | `"bc"` | 1 |
| 3 | 2 | `"ba"` | 3 |

在 `target` 中的位置分别为 `[0,2,1,3]`。唯一的逆序对是 **遍历位置** 的对 `(1,2)`，因为 `2 > 1`。

没有任何子节点排序可以产生 0 个逆序对。

**提示：**

- `1 <= n == words.length <= 104`
- `1 <= words[i].length <= 20`
- `words[i]` 仅包含从 `'a'` 到 `'j'` 的小写英文字母
- 所有 `words[i]` 都是 **唯一** 的
- `0 <= target[i] <= n - 1`
- `target` 是 0 到 `n - 1` 整数的一个排列

## English Statement

You are given an array `words` of `n` **unique** strings containing only lowercase English letters from `'a'` to `'j'`. You are also given an integer array `target` containing each index from 0 to `n - 1` exactly once.

Build a **prefix tree** from `words`:

- The root represents the empty string `""`.
- Each other node represents a different non-empty prefix of a word. The parent of a node is the prefix obtained by removing its last character.
- The node representing the complete word `words[i]` is marked with index `i`. A marked node may also have children.

You may choose the order of the children of **each node independently**. You cannot change which node is a child's parent.

Traverse the tree starting at the root. When visiting a node, first record its index if it is marked. Then visit its children in the chosen order, completing the traversal of each child before moving to the next. This is a **pre-order traversal**.

The recorded indices form an array `traversal` of length `n`. Let `pos[i]` be the position of index `i` in `target`.

An **inversion** is a pair of positions `(a, b)` such that `0 <= a < b < n` and `pos[traversal[a]] > pos[traversal[b]]`.

Return the **minimum possible number of inversions** over all choices of child orderings.

**Example 1:**

![](https://assets.leetcode.com/uploads/2026/03/04/screenshot-2026-03-04-at-55332pm.png)​​​​​​​​​​​​​​​​​​​​​

**Input:** words = \["bad","bag","fig","fed"\], target = \[3,1,0,2\]

**Output:** 2

**Explanation:**

Visit the root's `"f"` child before its `"b"` child. Within the `"f"` branch, visit `"fed"` before `"fig"`. Within the `"b"` branch, visit `"bag"` before `"bad"`.

This produces `traversal = [3,2,1,0]`:

| Traversal position | Word index | Word | Position in target |
| --- | --- | --- | --- |
| 0 | 3 | `"fed"` | 0 |
| 1 | 2 | `"fig"` | 3 |
| 2 | 1 | `"bag"` | 1 |
| 3 | 0 | `"bad"` | 2 |

The positions in `target` are `[0,3,1,2]`. The inversions are the pairs of **traversal positions** `(1,2)` and `(1,3)`, since `3 > 1` and `3 > 2`.

No child ordering produces fewer than 2 inversions.

**Example 2:**

**Input:** words = \["ab","ac","ba","bc"\], target = \[0,3,1,2\]

**Output:** 1

**Explanation:**

Visit the root's `"a"` child before its `"b"` child. Within these branches, visit `"ab"` before `"ac"`, and `"bc"` before `"ba"`.

This produces `traversal = [0,1,3,2]`:

| Traversal position | Word index | Word | Position in target |
| --- | --- | --- | --- |
| 0 | 0 | `"ab"` | 0 |
| 1 | 1 | `"ac"` | 2 |
| 2 | 3 | `"bc"` | 1 |
| 3 | 2 | `"ba"` | 3 |

The positions in `target` are `[0,2,1,3]`. The only inversion is the pair of **traversal positions** `(1,2)`, since `2 > 1`.

No child ordering produces zero inversions.

**Constraints:**

- `1 <= n == words.length <= 104`
- `1 <= words[i].length <= 20`
- `words[i]` contains only lowercase English letters from `'a'` to `'j'`​​​​​​​
- All `words[i]` are **unique**
- `0 <= target[i] <= n - 1`
- `target` is a permutation of integers from 0 to `n - 1`

## Hints

- Each child's subtree appears as one contiguous block in the traversal. Its internal ordering does not affect inversions between different child blocks.
- For each node, define `cost[a][b]` as the number of inversions contributed when child `a`'s block appears before child `b`'s block.
- Compute these costs by processing words in `target` order. Along each word's path, maintain counts of previously processed words in each child subtree.
- Each node has at most ten children, so use subset DP to find their best ordering. Appending child `b` adds `sum(cost[a][b])` over children already placed. Also count the fixed inversions between a marked node and its descendants, then sum the contributions across all nodes.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minInversions(self, words: list[str], target: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minInversions(vector<string>& words, vector<int>& target) {
        
    }
};
```
