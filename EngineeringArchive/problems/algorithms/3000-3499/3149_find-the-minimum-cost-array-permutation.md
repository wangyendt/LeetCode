---
id: "3149"
slug: "find-the-minimum-cost-array-permutation"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","dynamic-programming","bitmask"]
ac_rate: 40.656506447831184
likes: 18
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-minimum-cost-array-permutation/"
leetcode_com_url: "https://leetcode.com/problems/find-the-minimum-cost-array-permutation/"
---

# 3149. 找出分数最低的排列 / Find the Minimum Cost Array Permutation

## 中文题目

给你一个数组 `nums` ，它是 `[0, 1, 2, ..., n - 1]` 的一个排列 。对于任意一个 `[0, 1, 2, ..., n - 1]` 的排列 `perm` ，其 **分数** 定义为：

`score(perm) = |perm[0] - nums[perm[1]]| + |perm[1] - nums[perm[2]]| + ... + |perm[n - 1] - nums[perm[0]]|`

返回具有 **最低** 分数的排列 `perm` 。如果存在多个满足题意且分数相等的排列，则返回其中字典序最小的一个。

**示例 1：**

**输入：**nums = \[1,0,2\]

**输出：**\[0,1,2\]

**解释：**

**![](https://assets.leetcode.com/uploads/2024/04/04/example0gif.gif)**

字典序最小且分数最低的排列是 `[0,1,2]`。这个排列的分数是 `|0 - 0| + |1 - 2| + |2 - 1| = 2` 。

**示例 2：**

**输入：**nums = \[0,2,1\]

**输出：**\[0,2,1\]

**解释：**

**![](https://assets.leetcode.com/uploads/2024/04/04/example1gif.gif)**

字典序最小且分数最低的排列是 `[0,2,1]`。这个排列的分数是 `|0 - 1| + |2 - 2| + |1 - 0| = 2` 。

**提示：**

- `2 <= n == nums.length <= 14`
- `nums` 是 `[0, 1, 2, ..., n - 1]` 的一个排列。

## English Statement

You are given an array `nums` which is a permutation of `[0, 1, 2, ..., n - 1]`. The **score** of any permutation of `[0, 1, 2, ..., n - 1]` named `perm` is defined as:

`score(perm) = |perm[0] - nums[perm[1]]| + |perm[1] - nums[perm[2]]| + ... + |perm[n - 1] - nums[perm[0]]|`

Return the permutation `perm` which has the **minimum** possible score. If *multiple* permutations exist with this score, return the one that is lexicographically smallest among them.

**Example 1:**

**Input:** nums = \[1,0,2\]

**Output:** \[0,1,2\]

**Explanation:**

**![](https://assets.leetcode.com/uploads/2024/04/04/example0gif.gif)**

The lexicographically smallest permutation with minimum cost is `[0,1,2]`. The cost of this permutation is `|0 - 0| + |1 - 2| + |2 - 1| = 2`.

**Example 2:**

**Input:** nums = \[0,2,1\]

**Output:** \[0,2,1\]

**Explanation:**

**![](https://assets.leetcode.com/uploads/2024/04/04/example1gif.gif)**

The lexicographically smallest permutation with minimum cost is `[0,2,1]`. The cost of this permutation is `|0 - 1| + |2 - 2| + |1 - 0| = 2`.

**Constraints:**

- `2 <= n == nums.length <= 14`
- `nums` is a permutation of `[0, 1, 2, ..., n - 1]`.

## Hints

- The score function is cyclic, so we can always set `perm[0] = 0` for the smallest lexical order.
- It’s similar to the Traveling Salesman Problem. Use Dynamic Programming.
- Use a bitmask to track which elements have been assigned to `perm`.

## Similar Questions

- [访问所有节点的最短路径](https://leetcode.cn/problems/shortest-path-visiting-all-nodes/) (Hard)
- [最短超级串](https://leetcode.cn/problems/find-the-shortest-superstring/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def findPermutation(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findPermutation(vector<int>& nums) {
        
    }
};
```
