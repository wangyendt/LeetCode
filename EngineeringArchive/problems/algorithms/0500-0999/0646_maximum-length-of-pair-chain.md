---
id: "646"
slug: "maximum-length-of-pair-chain"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","dynamic-programming","sorting","longest-increasing-subsequence"]
ac_rate: 64.64783318314439
likes: 505
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-length-of-pair-chain/"
leetcode_com_url: "https://leetcode.com/problems/maximum-length-of-pair-chain/"
---

# 646. 最长数对链 / Maximum Length of Pair Chain

## 中文题目

给你一个由 `n` 个数对组成的数对数组 `pairs` ，其中 `pairs[i] = [lefti, righti]` 且 `lefti < righti`<sub> 。</sub>

现在，我们定义一种 **跟随** 关系，当且仅当 `b < c` 时，数对 `p2 = [c, d]` 才可以跟在 `p1 = [a, b]` 后面。我们用这种形式来构造 **数对链** 。

找出并返回能够形成的 **最长数对链的长度** 。

你不需要用到所有的数对，你可以以任何顺序选择其中的一些数对来构造。

**示例 1：**

```
输入：pairs = [[1,2], [2,3], [3,4]]
输出：2
解释：最长的数对链是 [1,2] -> [3,4] 。
```

**示例 2：**

```
输入：pairs = [[1,2],[7,8],[4,5]]
输出：3
解释：最长的数对链是 [1,2] -> [4,5] -> [7,8] 。
```

**提示：**

- `n == pairs.length`
- `1 <= n <= 1000`
- `-1000 <= lefti < righti <= 1000`

## English Statement

You are given an array of `n` pairs `pairs` where `pairs[i] = [lefti, righti]` and `lefti < righti`.

A pair `p2 = [c, d]` **follows** a pair `p1 = [a, b]` if `b < c`. A **chain** of pairs can be formed in this fashion.

Return *the length longest chain which can be formed*.

You do not need to use up all the given intervals. You can select pairs in any order.

**Example 1:**

```
Input: pairs = [[1,2],[2,3],[3,4]]
Output: 2
Explanation: The longest chain is [1,2] -> [3,4].
```

**Example 2:**

```
Input: pairs = [[1,2],[7,8],[4,5]]
Output: 3
Explanation: The longest chain is [1,2] -> [4,5] -> [7,8].
```

**Constraints:**

- `n == pairs.length`
- `1 <= n <= 1000`
- `-1000 <= lefti < righti <= 1000`

## Hints

_No hints available._

## Similar Questions

- [最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/) (Medium)
- [非递减子序列](https://leetcode.cn/problems/non-decreasing-subsequences/) (Medium)
- [构造最长非递减子数组](https://leetcode.cn/problems/longest-non-decreasing-subarray-from-two-arrays/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findLongestChain(vector<vector<int>>& pairs) {
        
    }
};
```
