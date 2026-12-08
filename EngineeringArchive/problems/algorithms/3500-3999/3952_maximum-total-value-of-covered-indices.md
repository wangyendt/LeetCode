---
id: "3952"
slug: "maximum-total-value-of-covered-indices"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","string","dynamic-programming"]
ac_rate: 48.38935574229692
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-total-value-of-covered-indices/"
leetcode_com_url: "https://leetcode.com/problems/maximum-total-value-of-covered-indices/"
---

# 3952. 下标覆盖处的最大总和 / Maximum Total Value of Covered Indices

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个长度为 `n` 的二进制字符串 `s`，其中 `s[i] == '1'` 表示下标 `i` 初始包含一个 **标记**，而 `s[i] == '0'` 表示没有标记。

你可以执行以下操作任意次：

- 选择一个当前位于下标 `i`（其中 `i > 0`）的 标记，且该标记之前 **未** 被移动过。
- 将这个标记从下标 `i` 移动到下标 `i - 1`。

在所有移动之后，如果一个下标包含一个 标记，则认为该下标被 **覆盖**。

返回一个整数，表示在最优地执行这些操作后，`nums` 中被覆盖下标处的 **最大总和**。

**示例 1：**

**输入：** nums = \[9,2,6,1\], s = "0101"

**输出：** 15

**解释：**

- 初始时，下标 1 和 3 包含标记。
- 将标记从下标 3 移动到下标 2。
- 将标记从下标 1 移动到下标 0。
- 被覆盖的下标为 `[0, 2]`，所以总值为 `nums[0] + nums[2] = 9 + 6 = 15`。

**示例 2：**

**输入：** nums = \[5,1,4\], s = "001"

**输出：** 4

**解释：**

- 初始时，只有下标 2 包含一个标记。
- 将标记留在下标 2 是最优的。
- 被覆盖的下标为 `[2]`，所以总值为 `nums[2] = 4`。

**示例 3：**

**输入：** nums = \[9,3,5\], s = "011"

**输出：** 14

**解释：**

- 初始时，下标 1 和 2 包含标记。
- 将标记从下标 1 移动到下标 0。
- 被覆盖的下标为 `[0, 2]`，所以总值为 `nums[0] + nums[2] = 9 + 5 = 14`。

**提示：**

- `1 <= n == nums.length == s.length <= 105`
- `1 <= nums[i] <= 105`
- `s[i]` 要么是 `'0'`，要么是 `'1'`

## English Statement

You are given an integer array `nums` of length `n` and a binary string `s` of length `n`, where `s[i] == '1'` means index `i` initially contains a **token** and `s[i] == '0'` means it does not.

You may perform the following operation any number of times:

- Choose a token currently located at index `i`, where `i > 0`, such that this token has **not** been moved before.
- Move this token from index `i` to index `i - 1`.

An index is considered **covered** if it contains a token after all moves.

Return an integer denoting the **maximum total value** of `nums` at the covered indices after optimally performing the operations.

**Example 1:**

**Input:** nums = \[9,2,6,1\], s = "0101"

**Output:** 15

**Explanation:**

- Initially, indices 1 and 3 contain tokens.
- Move the token from index 3 to index 2.
- Move the token from index 1 to index 0.
- The covered indices are `[0, 2]`, so the total value is `nums[0] + nums[2] = 9 + 6 = 15`.

**Example 2:**

**Input:** nums = \[5,1,4\], s = "001"

**Output:** 4

**Explanation:**

- Initially, only index 2 contains a token.
- It is optimal to leave the token at index 2.
- The covered index is `[2]`, so the total value is `nums[2] = 4`.

**Example 3:**

**Input:** nums = \[9,3,5\], s = "011"

**Output:** 14

**Explanation:**

- Initially, indices 1 and 2 contain tokens.
- Move the token from index 1 to index 0.
- The covered indices are `[0, 2]`, so the total value is `nums[0] + nums[2] = 9 + 5 = 14`.

**Constraints:**

- `1 <= n == nums.length == s.length <= 105`
- `1 <= nums[i] <= 105`
- ​​​​​​​`s[i]` is either `'0'` or `'1'`

## Hints

- 1a (Greedy). Consider each maximal block of consecutive tokens independently, together with the index immediately before the block if it exists.
- 1b (Greedy). From this range, every index except one can be covered, so subtract the minimum `nums` value in the range.
- 2a (DP). A token at index `i` can only end at `i` or `i - 1`.
- 2b (DP). Process indices from left to right and keep whether the previous index is already covered; try both choices for the current token when possible.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxTotal(self, nums: List[int], s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxTotal(vector<int>& nums, string s) {
        
    }
};
```
