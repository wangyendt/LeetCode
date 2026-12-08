---
id: "3250"
slug: "find-the-count-of-monotonic-pairs-i"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","math","dynamic-programming","combinatorics","prefix-sum"]
ac_rate: 65.95527553465259
likes: 40
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-count-of-monotonic-pairs-i/"
leetcode_com_url: "https://leetcode.com/problems/find-the-count-of-monotonic-pairs-i/"
---

# 3250. 单调数组对的数目 I / Find the Count of Monotonic Pairs I

## 中文题目

给你一个长度为 `n` 的 **正** 整数数组 `nums` 。

如果两个 **非负** 整数数组 `(arr1, arr2)` 满足以下条件，我们称它们是 **单调** 数组对：

- 两个数组的长度都是 `n` 。
- `arr1` 是单调 **非递减** 的，换句话说 `arr1[0] <= arr1[1] <= ... <= arr1[n - 1]` 。
- `arr2` 是单调 **非递增** 的，换句话说 `arr2[0] >= arr2[1] >= ... >= arr2[n - 1]` 。
- 对于所有的 `0 <= i <= n - 1` 都有 `arr1[i] + arr2[i] == nums[i]` 。

请你返回所有 **单调** 数组对的数目。

由于答案可能很大，请你将它对 `109 + 7` **取余** 后返回。

**示例 1：**

**输入：**nums = \[2,3,2\]

**输出：**4

**解释：**

单调数组对包括：

1. `([0, 1, 1], [2, 2, 1])`
2. `([0, 1, 2], [2, 2, 0])`
3. `([0, 2, 2], [2, 1, 0])`
4. `([1, 2, 2], [1, 1, 0])`

**示例 2：**

**输入：**nums = \[5,5,5,5\]

**输出：**126

**提示：**

- `1 <= n == nums.length <= 2000`
- `1 <= nums[i] <= 50`

## English Statement

You are given an array of **positive** integers `nums` of length `n`.

We call a pair of **non-negative** integer arrays `(arr1, arr2)` **monotonic** if:

- The lengths of both arrays are `n`.
- `arr1` is monotonically **non-decreasing**, in other words, `arr1[0] <= arr1[1] <= ... <= arr1[n - 1]`.
- `arr2` is monotonically **non-increasing**, in other words, `arr2[0] >= arr2[1] >= ... >= arr2[n - 1]`.
- `arr1[i] + arr2[i] == nums[i]` for all `0 <= i <= n - 1`.

Return the count of **monotonic** pairs.

Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** nums = \[2,3,2\]

**Output:** 4

**Explanation:**

The good pairs are:

1. `([0, 1, 1], [2, 2, 1])`
2. `([0, 1, 2], [2, 2, 0])`
3. `([0, 2, 2], [2, 1, 0])`
4. `([1, 2, 2], [1, 1, 0])`

**Example 2:**

**Input:** nums = \[5,5,5,5\]

**Output:** 126

**Constraints:**

- `1 <= n == nums.length <= 2000`
- `1 <= nums[i] <= 50`

## Hints

- Let `dp[i][s]` is the number of monotonic pairs of length `i` with the `arr1[i - 1] = s`.
- If `arr1[i - 1] = s`, `arr2[i - 1] = nums[i - 1] - s`.
- Check if the state in recurrence is valid.

## Similar Questions

- [单调数列](https://leetcode.cn/problems/monotonic-array/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countOfPairs(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countOfPairs(vector<int>& nums) {
        
    }
};
```
