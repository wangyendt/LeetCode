---
id: "3715"
slug: "sum-of-perfect-square-ancestors"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","array","hash-table","math","counting","number-theory"]
ac_rate: 54.148471615720524
likes: 15
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-perfect-square-ancestors/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-perfect-square-ancestors/"
---

# 3715. 完全平方数的祖先个数总和 / Sum of Perfect Square Ancestors

## 中文题目

给你一个整数 `n`，以及一棵以节点 0 为根、包含 `n` 个节点（编号从 0 到 `n - 1`）的无向树。该树由一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [ui, vi]` 表示在节点 `ui` 与节点 `vi` 之间有一条无向边。

同时给你一个整数数组 `nums`，其中 `nums[i]` 是分配给节点 `i` 的正整数。

定义值 `ti` 为：节点 `i` 的 **祖先** 节点中，满足乘积 `nums[i] * nums[ancestor]` 为 **完全平方数** 的祖先个数。

请返回所有节点 `i`（范围为 `[1, n - 1]`）的 `ti` 之和。

**说明**：

- 在有根树中，节点 `i` 的**祖先**是指从节点 `i` 到根节点 0 的路径上、**不包括** `i` 本身的所有节点。
- **完全平方数**是可以表示为某个整数与其自身乘积的数，例如 `1、4、9、16`。

**示例 1：**

**输入：** n = 3, edges = \[\[0,1\],\[1,2\]\], nums = \[2,8,2\]

**输出：** 3

**解释：**

| `i` | **祖先** | `nums[i] * nums[ancestor]` | 平方数检查 | `ti` |
| --- | --- | --- | --- | --- |
| 1 | \[0\] | `nums[1] * nums[0] = 8 * 2 = 16` | 16 是完全平方数 | 1 |
| 2 | \[1, 0\] | `nums[2] * nums[1] = 2 * 8 = 16`<br> `nums[2] * nums[0] = 2 * 2 = 4` | 4 和 16 都是完全平方数 | 2 |

因此，所有非根节点的有效祖先配对总数为 `1 + 2 = 3`。

**示例 2：**

**输入：** n = 3, edges = \[\[0,1\],\[0,2\]\], nums = \[1,2,4\]

**输出：** 1

**解释：**

| `i` | **祖先** | `nums[i] * nums[ancestor]` | 平方数检查 | `ti` |
| --- | --- | --- | --- | --- |
| 1 | \[0\] | `nums[1] * nums[0] = 2 * 1 = 2` | 2 **不是** 完全平方数 | 0 |
| 2 | \[0\] | `nums[2] * nums[0] = 4 * 1 = 4` | 4 是完全平方数 | 1 |

因此，所有非根节点的有效祖先配对总数为 1。

**示例 3：**

**输入：** n = 4, edges = \[\[0,1\],\[0,2\],\[1,3\]\], nums = \[1,2,9,4\]

**输出：** 2

**解释：**

| `i` | **祖先** | `nums[i] * nums[ancestor]` | 平方数检查 | `ti` |
| --- | --- | --- | --- | --- |
| 1 | \[0\] | `nums[1] * nums[0] = 2 * 1 = 2` | 2 **不是** 完全平方数 | 0 |
| 2 | \[0\] | `nums[2] * nums[0] = 9 * 1 = 9` | 9 是完全平方数 | 1 |
| 3 | \[1, 0\] | `nums[3] * nums[1] = 4 * 2 = 8`<br> `nums[3] * nums[0] = 4 * 1 = 4` | 只有 4 是完全平方数 | 1 |

因此，所有非根节点的有效祖先配对总数为 `0 + 1 + 1 = 2`。

**提示：**

- `1 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] = [ui, vi]`
- `0 <= ui, vi <= n - 1`
- `nums.length == n`
- `1 <= nums[i] <= 105`
- 输入保证 `edges` 表示一棵有效的树。

## English Statement

You are given an integer `n` and an undirected tree rooted at node 0 with `n` nodes numbered from 0 to `n - 1`. This is represented by a 2D array `edges` of length `n - 1`, where `edges[i] = [ui, vi]` indicates an undirected edge between nodes `ui` and `vi`.

You are also given an integer array `nums`, where `nums[i]` is the positive integer assigned to node `i`.

Define a value `ti` as the number of **ancestors** of node `i` such that the product `nums[i] * nums[ancestor]` is a **perfect square**.

Return the sum of all `ti` values for all nodes `i` in range `[1, n - 1]`.

**Note**:

- In a rooted tree, the **ancestors** of node `i` are all nodes on the path from node `i` to the root node 0, **excluding** `i` itself.

**Example 1:**

**Input:** n = 3, edges = \[\[0,1\],\[1,2\]\], nums = \[2,8,2\]

**Output:** 3

**Explanation:**

| `i` | **Ancestors** | `nums[i] * nums[ancestor]` | Square Check | `ti` |
| --- | --- | --- | --- | --- |
| 1 | \[0\] | `nums[1] * nums[0] = 8 * 2 = 16` | 16 is a perfect square | 1 |
| 2 | \[1, 0\] | `nums[2] * nums[1] = 2 * 8 = 16`<br> `nums[2] * nums[0] = 2 * 2 = 4` | Both 4 and 16 are perfect squares | 2 |

Thus, the total number of valid ancestor pairs across all non-root nodes is `1 + 2 = 3`.

**Example 2:**

**Input:** n = 3, edges = \[\[0,1\],\[0,2\]\], nums = \[1,2,4\]

**Output:** 1

**Explanation:**

| `i` | **Ancestors** | `nums[i] * nums[ancestor]` | Square Check | `ti` |
| --- | --- | --- | --- | --- |
| 1 | \[0\] | `nums[1] * nums[0] = 2 * 1 = 2` | 2 is **not** a perfect square | 0 |
| 2 | \[0\] | `nums[2] * nums[0] = 4 * 1 = 4` | 4 is a perfect square | 1 |

Thus, the total number of valid ancestor pairs across all non-root nodes is 1.

**Example 3:**

**Input:** n = 4, edges = \[\[0,1\],\[0,2\],\[1,3\]\], nums = \[1,2,9,4\]

**Output:** 2

**Explanation:**

| `i` | **Ancestors** | `nums[i] * nums[ancestor]` | Square Check | `ti` |
| --- | --- | --- | --- | --- |
| 1 | \[0\] | `nums[1] * nums[0] = 2 * 1 = 2` | 2 is **not** a perfect square | 0 |
| 2 | \[0\] | `nums[2] * nums[0] = 9 * 1 = 9` | 9 is a perfect square | 1 |
| 3 | \[1, 0\] | `nums[3] * nums[1] = 4 * 2 = 8`<br> `nums[3] * nums[0] = 4 * 1 = 4` | Only 4 is a perfect square | 1 |

Thus, the total number of valid ancestor pairs across all non-root nodes is `0 + 1 + 1 = 2`.

**Constraints:**

- `1 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] = [ui, vi]`
- `0 <= ui, vi <= n - 1`
- `nums.length == n`
- `1 <= nums[i] <= 105`
- The input is generated such that `edges` represents a valid tree.

## Hints

- Notice that the product `nums[i] * nums[ancestor]` is a perfect square if and only if both numbers have the same "square-free kernel" (i.e., after removing all even powers of primes, the remaining product is identical).
- Precompute the square-free representation of every node's value using prime factorization up to `max(nums[i])`.
- Perform a DFS from the root. While traversing down the tree, maintain a frequency map of the square-free values of the ancestors.
- For each node, the number of valid ancestors equals the count of ancestors with the same square-free value.
- Carefully backtrack the frequency map after finishing a subtree to maintain correctness.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sumOfAncestors(self, n: int, edges: List[List[int]], nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long sumOfAncestors(int n, vector<vector<int>>& edges, vector<int>& nums) {
        
    }
};
```
