---
id: "1523"
slug: "count-odd-numbers-in-an-interval-range"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 52.76212736074107
likes: 153
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-odd-numbers-in-an-interval-range/"
leetcode_com_url: "https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/"
---

# 1523. 在区间范围内统计奇数数目 / Count Odd Numbers in an Interval Range

## 中文题目

给你两个非负整数 `low` 和 `high` 。请你返回 `low` 和 `high` 之间（包括二者）奇数的数目。

**示例 1：**

```
输入：low = 3, high = 7
输出：3
解释：3 到 7 之间奇数数字为 [3,5,7] 。
```

**示例 2：**

```
输入：low = 8, high = 10
输出：1
解释：8 到 10 之间奇数数字为 [9] 。
```

**提示：**

- `0 <= low <= high <= 10^9`

## English Statement

Given two non-negative integers `low` and `high`. Return the *count of odd numbers between* `low` *and* `high` *(inclusive)*.

**Example 1:**

```
Input: low = 3, high = 7
Output: 3
Explanation: The odd numbers between 3 and 7 are [3,5,7].
```

**Example 2:**

```
Input: low = 8, high = 10
Output: 1
Explanation: The odd numbers between 8 and 10 are [9].
```

**Constraints:**

- `0 <= low <= high <= 10^9`

## Hints

- If the range (high - low + 1) is even, the number of even and odd numbers in this range will be the same.
- If the range (high - low + 1) is odd, the solution will depend on the parity of high and low.

## Similar Questions

- [检查按位或是否存在尾随零](https://leetcode.cn/problems/check-if-bitwise-or-has-trailing-zeros/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countOdds(self, low: int, high: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countOdds(int low, int high) {
        
    }
};
```
