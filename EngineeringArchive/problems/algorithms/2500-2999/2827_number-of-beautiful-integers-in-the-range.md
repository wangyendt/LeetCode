---
id: "2827"
slug: "number-of-beautiful-integers-in-the-range"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","dynamic-programming"]
ac_rate: 38.37240159221584
likes: 33
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-beautiful-integers-in-the-range/"
leetcode_com_url: "https://leetcode.com/problems/number-of-beautiful-integers-in-the-range/"
---

# 2827. 范围中美丽整数的数目 / Number of Beautiful Integers in the Range

## 中文题目

给你正整数 `low` ，`high` 和 `k` 。

如果一个数满足以下两个条件，那么它是 **美丽的** ：

- 偶数数位的数目与奇数数位的数目相同。
- 这个整数可以被 `k` 整除。

请你返回范围 `[low, high]` 中美丽整数的数目。

**示例 1：**

```
输入：low = 10, high = 20, k = 3
输出：2
解释：给定范围中有 2 个美丽数字：[12,18]
- 12 是美丽整数，因为它有 1 个奇数数位和 1 个偶数数位，而且可以被 k = 3 整除。
- 18 是美丽整数，因为它有 1 个奇数数位和 1 个偶数数位，而且可以被 k = 3 整除。
以下是一些不是美丽整数的例子：
- 16 不是美丽整数，因为它不能被 k = 3 整除。
- 15 不是美丽整数，因为它的奇数数位和偶数数位的数目不相等。
给定范围内总共有 2 个美丽整数。
```

**示例 2：**

```
输入：low = 1, high = 10, k = 1
输出：1
解释：给定范围中有 1 个美丽数字：[10]
- 10 是美丽整数，因为它有 1 个奇数数位和 1 个偶数数位，而且可以被 k = 1 整除。
给定范围内总共有 1 个美丽整数。
```

**示例 3：**

```
输入：low = 5, high = 5, k = 2
输出：0
解释：给定范围中有 0 个美丽数字。
- 5 不是美丽整数，因为它的奇数数位和偶数数位的数目不相等。
```

**提示：**

- `0 < low <= high <= 109`
- `0 < k <= 20`

## English Statement

You are given positive integers `low`, `high`, and `k`.

A number is **beautiful** if it meets both of the following conditions:

- The count of even digits in the number is equal to the count of odd digits.
- The number is divisible by `k`.

Return *the number of beautiful integers in the range* `[low, high]`.

**Example 1:**

```
Input: low = 10, high = 20, k = 3
Output: 2
Explanation: There are 2 beautiful integers in the given range: [12,18]. 
- 12 is beautiful because it contains 1 odd digit and 1 even digit, and is divisible by k = 3.
- 18 is beautiful because it contains 1 odd digit and 1 even digit, and is divisible by k = 3.
Additionally we can see that:
- 16 is not beautiful because it is not divisible by k = 3.
- 15 is not beautiful because it does not contain equal counts even and odd digits.
It can be shown that there are only 2 beautiful integers in the given range.
```

**Example 2:**

```
Input: low = 1, high = 10, k = 1
Output: 1
Explanation: There is 1 beautiful integer in the given range: [10].
- 10 is beautiful because it contains 1 odd digit and 1 even digit, and is divisible by k = 1.
It can be shown that there is only 1 beautiful integer in the given range.
```

**Example 3:**

```
Input: low = 5, high = 5, k = 2
Output: 0
Explanation: There are 0 beautiful integers in the given range.
- 5 is not beautiful because it is not divisible by k = 2 and it does not contain equal even and odd digits.
```

**Constraints:**

- `0 < low <= high <= 109`
- `0 < k <= 20`

## Hints

- The intended solution uses Dynamic Programming.
- Let `  f(n)  ` denote number of beautiful integers in the range `  [1…n]  `, then the answer is `  f(r) - f(l-1)  `.

## Similar Questions

- [统计逐位非递减的整数](https://leetcode.cn/problems/count-numbers-with-non-decreasing-digits/) (Hard)
- [统计偶好数](https://leetcode.cn/problems/count-evenly-good-integers/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numberOfBeautifulIntegers(self, low: int, high: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfBeautifulIntegers(int low, int high, int k) {
        
    }
};
```
