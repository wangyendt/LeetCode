---
id: "3130"
slug: "find-all-possible-stable-binary-arrays-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["dynamic-programming","prefix-sum"]
ac_rate: 65.76816185040194
likes: 48
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-all-possible-stable-binary-arrays-ii/"
leetcode_com_url: "https://leetcode.com/problems/find-all-possible-stable-binary-arrays-ii/"
---

# 3130. 找出所有稳定的二进制数组 II / Find All Possible Stable Binary Arrays II

## 中文题目

给你 3 个正整数 `num_zeros` ，`num_ones` 和 `limit` 。

一个 二进制数组 `arr` 如果满足以下条件，那么我们称它是 **稳定的** ：

- 0 在 `arr` 中出现次数 **恰好** 为 `num_zeros`。
- 1 在 `arr` 中出现次数 **恰好** 为 `num_ones`。
- `arr` 中每个长度超过 `limit` 的 子数组 都 **同时** 包含 0 和 1 。

请你返回一个整数，表示 **稳定** 二进制数组的 *总* 数目。

由于答案可能很大，将它对 `109 + 7` **取余** 后返回。

**示例 1：**

**输入：**zero = 1, one = 1, limit = 2

**输出：**2

**解释：**

两个稳定的二进制数组为 `[1,0]` 和 `[0,1]` ，两个数组都有一个 0 和一个 1 ，且没有子数组长度大于 2 。

**示例 2：**

**输入：**zero = 1, one = 2, limit = 1

**输出：**1

**解释：**

唯一稳定的二进制数组是 `[1,0,1]` 。

二进制数组 `[1,1,0]` 和 `[0,1,1]` 都有长度为 2 且元素全都相同的子数组，所以它们不稳定。

**示例 3：**

**输入：**zero = 3, one = 3, limit = 2

**输出：**14

**解释：**

所有稳定的二进制数组包括 `[0,0,1,0,1,1]` ，`[0,0,1,1,0,1]` ，`[0,1,0,0,1,1]` ，`[0,1,0,1,0,1]` ，`[0,1,0,1,1,0]` ，`[0,1,1,0,0,1]` ，`[0,1,1,0,1,0]` ，`[1,0,0,1,0,1]` ，`[1,0,0,1,1,0]` ，`[1,0,1,0,0,1]` ，`[1,0,1,0,1,0]` ，`[1,0,1,1,0,0]` ，`[1,1,0,0,1,0]` 和 `[1,1,0,1,0,0]` 。

**提示：**

- `1 <= zero, one, limit <= 1000`

## English Statement

You are given 3 positive integers `num_zeros`, `num_ones`, and `limit`.

A binary array `arr` is called **stable** if:

- The number of occurrences of 0 in `arr` is **exactly** `num_zeros`.
- The number of occurrences of 1 in `arr` is **exactly** `num_ones`.
- Each subarray of `arr` with a size greater than `limit` must contain **at least** one occurrence of **both** 0 and 1.

Return an integer denoting the *total* number of **stable** binary arrays.

Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** zero = 1, one = 1, limit = 2

**Output:** 2

**Explanation:**

The two possible stable binary arrays are `[1,0]` and `[0,1]`.

**Example 2:**

**Input:** zero = 1, one = 2, limit = 1

**Output:** 1

**Explanation:**

The only possible stable binary array is `[1,0,1]`.

**Example 3:**

**Input:** zero = 3, one = 3, limit = 2

**Output:** 14

**Explanation:**

All the possible stable binary arrays are `[0,0,1,0,1,1]`, `[0,0,1,1,0,1]`, `[0,1,0,0,1,1]`, `[0,1,0,1,0,1]`, `[0,1,0,1,1,0]`, `[0,1,1,0,0,1]`, `[0,1,1,0,1,0]`, `[1,0,0,1,0,1]`, `[1,0,0,1,1,0]`, `[1,0,1,0,0,1]`, `[1,0,1,0,1,0]`, `[1,0,1,1,0,0]`, `[1,1,0,0,1,0]`, and `[1,1,0,1,0,0]`.

**Constraints:**

- `1 <= zero, one, limit <= 1000`

## Hints

- Let `dp[x][y][z = 0/1]` be the number of stable arrays with exactly `x` zeros, `y` ones, and the last element is `z`. (0 or 1). `dp[x][y][0] + dp[x][y][1]` is the answer for given `(x, y)`.
- If we have already placed `x` 1 and `y` 0, if we place a group of `k` 0, the number of ways is `dp[x-k][y][1]`. We can place a group with size `i`, where `i` varies from 1 to `min(limit, zero - x)`. Similarly, we can solve by placing a group of ones.
- Speed up the calculation using prefix arrays to store the sum of `dp` states.

## Similar Questions

- [连续数组](https://leetcode.cn/problems/contiguous-array/) (Medium)
- [和相同的二元子数组](https://leetcode.cn/problems/binary-subarrays-with-sum/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numberOfStableArrays(self, zero: int, one: int, limit: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfStableArrays(int zero, int one, int limit) {
        
    }
};
```
