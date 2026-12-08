---
id: "3533"
slug: "concatenated-divisibility"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","dynamic-programming","bitmask"]
ac_rate: 44.49365814374874
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/concatenated-divisibility/"
leetcode_com_url: "https://leetcode.com/problems/concatenated-divisibility/"
---

# 3533. 判断连接可整除性 / Concatenated Divisibility

## 中文题目

给你一个正整数数组 `nums` 和一个正整数 `k`。

当 `nums` 的一个 排列 中的所有数字，按照排列顺序 **连接其十进制表示** 后形成的数可以 **被** `k` 整除时，我们称该排列形成了一个 **可整除连接** 。

返回能够形成 **可整除连接** 且 **字典序 最小** 的排列（按整数列表的形式表示）。如果不存在这样的排列，返回一个空列表。

**示例 1：**

**输入:** nums = \[3,12,45\], k = 5

**输出:** \[3,12,45\]

**解释:**

| 排列 | 连接后的值 | 是否能被 5 整除 |
| --- | --- | --- |
| \[3, 12, 45\] | 31245 | 是 |
| \[3, 45, 12\] | 34512 | 否 |
| \[12, 3, 45\] | 12345 | 是 |
| \[12, 45, 3\] | 12453 | 否 |
| \[45, 3, 12\] | 45312 | 否 |
| \[45, 12, 3\] | 45123 | 否 |

可以形成可整除连接且字典序最小的排列是 `[3,12,45]`。

**示例 2：**

**输入:** nums = \[10,5\], k = 10

**输出:** \[5,10\]

**解释:**

| 排列 | 连接后的值 | 是否能被 10 整除 |
| --- | --- | --- |
| \[5, 10\] | 510 | 是 |
| \[10, 5\] | 105 | 否 |

可以形成可整除连接且字典序最小的排列是 `[5,10]`。

**示例 3：**

**输入:** nums = \[1,2,3\], k = 5

**输出:** \[\]

**解释:**

由于不存在任何可以形成有效可整除连接的排列，因此返回空列表。

**提示：**

- `1 <= nums.length <= 13`
- `1 <= nums[i] <= 105`
- `1 <= k <= 100`

## English Statement

You are given an array of positive integers `nums` and a positive integer `k`.

A permutation of `nums` is said to form a **divisible concatenation** if, when you *concatenate* *the decimal representations* of the numbers in the order specified by the permutation, the resulting number is **divisible by** `k`.

Return the **lexicographically smallest** permutation (when considered as a list of integers) that forms a **divisible concatenation**. If no such permutation exists, return an empty list.

**Example 1:**

**Input:** nums = \[3,12,45\], k = 5

**Output:** \[3,12,45\]

**Explanation:**

| Permutation | Concatenated Value | Divisible by 5 |
| --- | --- | --- |
| \[3, 12, 45\] | 31245 | Yes |
| \[3, 45, 12\] | 34512 | No |
| \[12, 3, 45\] | 12345 | Yes |
| \[12, 45, 3\] | 12453 | No |
| \[45, 3, 12\] | 45312 | No |
| \[45, 12, 3\] | 45123 | No |

The lexicographically smallest permutation that forms a divisible concatenation is `[3,12,45]`.

**Example 2:**

**Input:** nums = \[10,5\], k = 10

**Output:** \[5,10\]

**Explanation:**

| Permutation | Concatenated Value | Divisible by 10 |
| --- | --- | --- |
| \[5, 10\] | 510 | Yes |
| \[10, 5\] | 105 | No |

The lexicographically smallest permutation that forms a divisible concatenation is `[5,10]`.

**Example 3:**

**Input:** nums = \[1,2,3\], k = 5

**Output:** \[\]

**Explanation:**

Since no permutation of `nums` forms a valid divisible concatenation, return an empty list.

**Constraints:**

- `1 <= nums.length <= 13`
- `1 <= nums[i] <= 105`
- `1 <= k <= 100`

## Hints

- Can we write a recursive solution for this?
- Can we use bitmasks with dynamic programming to optimize the above recursion?
- Use the idea of bitmask-based dynamic programming.
- Use the idea to reconstruct the answer from the dynamic programming table using the state variables, such as `mask` and `remainder`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def concatenatedDivisibility(self, nums: List[int], k: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> concatenatedDivisibility(vector<int>& nums, int k) {
        
    }
};
```
