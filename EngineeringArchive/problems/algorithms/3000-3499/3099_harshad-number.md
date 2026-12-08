---
id: "3099"
slug: "harshad-number"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 84.70656259034403
likes: 33
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/harshad-number/"
leetcode_com_url: "https://leetcode.com/problems/harshad-number/"
---

# 3099. 哈沙德数 / Harshad Number

## 中文题目

如果一个整数能够被其各个数位上的数字之和整除，则称之为 **哈沙德数**（Harshad number）。给你一个整数 `x` 。如果 `x` 是 **哈沙德数** ，则返回 `x` 各个数位上的数字之和，否则，返回 `-1` 。

**示例 1：**

**输入：** x = 18

**输出：** 9

**解释：**

`x` 各个数位上的数字之和为 `9` 。`18` 能被 `9` 整除。因此 `18` 是哈沙德数，答案是 `9` 。

**示例 2：**

**输入：** x = 23

**输出：** -1

**解释：**

`x` 各个数位上的数字之和为 `5` 。`23` 不能被 `5` 整除。因此 `23` 不是哈沙德数，答案是 `-1` 。

**提示：**

- `1 <= x <= 100`

## English Statement

An integer divisible by the **sum** of its digits is said to be a **Harshad** number. You are given an integer `x`. Return *the sum of the digits* of `x` if `x` is a **Harshad** number, otherwise, return `-1`*.*

**Example 1:**

**Input:** x = 18

**Output:** 9

**Explanation:**

The sum of digits of `x` is `9`. `18` is divisible by `9`. So `18` is a Harshad number and the answer is `9`.

**Example 2:**

**Input:** x = 23

**Output:** -1

**Explanation:**

The sum of digits of `x` is `5`. `23` is not divisible by `5`. So `23` is not a Harshad number and the answer is `-1`.

**Constraints:**

- `1 <= x <= 100`

## Hints

- Use a while loop and divide `x` by `10` to find the sum of the digits of `x`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumOfTheDigitsOfHarshadNumber(int x) {
        
    }
};
```
