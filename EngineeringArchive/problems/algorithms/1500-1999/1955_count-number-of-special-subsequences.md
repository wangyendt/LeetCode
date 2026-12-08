---
id: "1955"
slug: "count-number-of-special-subsequences"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 53.94391256460222
likes: 48
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-number-of-special-subsequences/"
leetcode_com_url: "https://leetcode.com/problems/count-number-of-special-subsequences/"
---

# 1955. 统计特殊子序列的数目 / Count Number of Special Subsequences

## 中文题目

**特殊序列** 是由 **正整数** 个 `0` ，紧接着 **正整数** 个 `1` ，最后 **正整数** 个 `2` 组成的序列。

- 比方说，`[0,1,2]` 和 `[0,0,1,1,1,2]` 是特殊序列。
- 相反，`[2,1,0]` ，`[1]` 和 `[0,1,2,0]` 就不是特殊序列。

给你一个数组 `nums` （**仅** 包含整数 `0`，`1` 和 `2`），请你返回 **不同特殊子序列的数目** 。由于答案可能很大，请你将它对 `109 + 7` **取余** 后返回。

一个数组的 **子序列** 是从原数组中删除零个或者若干个元素后，剩下元素不改变顺序得到的序列。如果两个子序列的 **下标集合** 不同，那么这两个子序列是 **不同的** 。

**示例 1：**

```
输入：nums = [0,1,2,2]
输出：3
解释：特殊子序列为 [0,1,2,2]，[0,1,2,2] 和 [0,1,2,2] 。
```

**示例 2：**

```
输入：nums = [2,2,0,0]
输出：0
解释：数组 [2,2,0,0] 中没有特殊子序列。
```

**示例 3：**

```
输入：nums = [0,1,2,0,1,2]
输出：7
解释：特殊子序列包括：
- [0,1,2,0,1,2]
- [0,1,2,0,1,2]
- [0,1,2,0,1,2]
- [0,1,2,0,1,2]
- [0,1,2,0,1,2]
- [0,1,2,0,1,2]
- [0,1,2,0,1,2]
```

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 2`

## English Statement

A sequence is **special** if it consists of a **positive** number of `0`s, followed by a **positive** number of `1`s, then a **positive** number of `2`s.

- For example, `[0,1,2]` and `[0,0,1,1,1,2]` are special.
- In contrast, `[2,1,0]`, `[1]`, and `[0,1,2,0]` are not special.

Given an array `nums` (consisting of **only** integers `0`, `1`, and `2`), return *the **number of different subsequences** that are special*. Since the answer may be very large, **return it modulo** `109 + 7`.

A **subsequence** of an array is a sequence that can be derived from the array by deleting some or no elements without changing the order of the remaining elements. Two subsequences are **different** if the **set of indices** chosen are different.

**Example 1:**

```
Input: nums = [0,1,2,2]
Output: 3
Explanation: The special subsequences are bolded [0,1,2,2], [0,1,2,2], and [0,1,2,2].
```

**Example 2:**

```
Input: nums = [2,2,0,0]
Output: 0
Explanation: There are no special subsequences in [2,2,0,0].
```

**Example 3:**

```
Input: nums = [0,1,2,0,1,2]
Output: 7
Explanation: The special subsequences are bolded:
- [0,1,2,0,1,2]
- [0,1,2,0,1,2]
- [0,1,2,0,1,2]
- [0,1,2,0,1,2]
- [0,1,2,0,1,2]
- [0,1,2,0,1,2]
- [0,1,2,0,1,2]
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 2`

## Hints

- Can we first solve a simpler problem? Counting the number of subsequences with 1s followed by 0s.
- How can we keep track of the partially matched subsequences to help us find the answer?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countSpecialSubsequences(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countSpecialSubsequences(vector<int>& nums) {
        
    }
};
```
