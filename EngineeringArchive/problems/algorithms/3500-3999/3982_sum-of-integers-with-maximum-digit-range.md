---
id: "3982"
slug: "sum-of-integers-with-maximum-digit-range"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 78.91608391608392
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-integers-with-maximum-digit-range/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-integers-with-maximum-digit-range/"
---

# 3982. 最大数字范围的整数之和 / Sum of Integers with Maximum Digit Range

## 中文题目

给你一个整数数组 `nums`。

一个整数的 **数字范围** 定义为其 **最大** 数字与 **最小** 数字之间的差。

例如，5724 的数字范围为 `7 - 2 = 5`。

返回 `nums` 中所有 **数字范围** 等于数组中 **最大数字范围** 的整数之和。

**示例 1：**

**输入：** nums = \[5724,111,350\]

**输出：** 6074

**解释：**

| `i` | `nums[i]` | 最大数字 | 最小数字 | 数字范围 |
| --- | --- | --- | --- | --- |
| 0 | 5724 | 7 | 2 | 5 |
| 1 | 111 | 1 | 1 | 0 |
| 2 | 350 | 5 | 0 | 5 |

最大数字范围为 5。数字范围为 5 的整数是 5724 和 350，因此答案为 `5724 + 350 = 6074`。

**示例 2：**

**输入：** nums = \[90,900\]

**输出：** 990

**解释：**

| `i` | `nums[i]` | 最大数字 | 最小数字 | 数字范围 |
| --- | --- | --- | --- | --- |
| 0 | 90 | 9 | 0 | 9 |
| 1 | 900 | 9 | 0 | 9 |

最大数字范围为 9。两个整数的数字范围都是 9 ，因此答案为 `90 + 900 = 990`。

**提示：**

- `1 <= nums.length <= 100`
- `10 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

The **digit range** of an integer is defined as the difference between its **largest** digit and **smallest** digit.

For example, the digit range of 5724 is `7 - 2 = 5`.

Return the sum of all integers in `nums` whose **digit range** is equal to the **maximum digit range** among all integers in the array.

**Example 1:**

**Input:** nums = \[5724,111,350\]

**Output:** 6074

**Explanation:**

| `i` | `nums[i]` | Largest | Smallest | Digit Range |
| --- | --- | --- | --- | --- |
| 0 | 5724 | 7 | 2 | 5 |
| 1 | 111 | 1 | 1 | 0 |
| 2 | 350 | 5 | 0 | 5 |

The maximum digit range is 5. The integers with this digit range are 5724 and 350, so the answer is `5724 + 350 = 6074`.

**Example 2:**

**Input:** nums = \[90,900\]

**Output:** 990

**Explanation:**

| `i` | `nums[i]` | Largest | Smallest | Digit Range |
| --- | --- | --- | --- | --- |
| 0 | 90 | 9 | 0 | 9 |
| 1 | 900 | 9 | 0 | 9 |

The maximum digit range is 9. Both integers have this digit range, so the answer is `90 + 900 = 990`.

**Constraints:**

- `1 <= nums.length <= 100`
- `10 <= nums[i] <= 105`

## Hints

- Compute the digit range of each number by scanning its decimal digits.
- First find the maximum digit range, then sum all numbers whose digit range equals it.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxDigitRange(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxDigitRange(vector<int>& nums) {
        
    }
};
```
