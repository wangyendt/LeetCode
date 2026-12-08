---
id: "2376"
slug: "count-special-integers"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","dynamic-programming"]
ac_rate: 60.10838634081018
likes: 161
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-special-integers/"
leetcode_com_url: "https://leetcode.com/problems/count-special-integers/"
---

# 2376. 统计特殊整数 / Count Special Integers

## 中文题目

如果一个正整数每一个数位都是 **互不相同** 的，我们称它是 **特殊整数** 。

给你一个 **正** 整数 `n` ，请你返回区间 `[1, n]` 之间特殊整数的数目。

**示例 1：**

```
输入：n = 20
输出：19
解释：1 到 20 之间所有整数除了 11 以外都是特殊整数。所以总共有 19 个特殊整数。
```

**示例 2：**

```
输入：n = 5
输出：5
解释：1 到 5 所有整数都是特殊整数。
```

**示例 3：**

```
输入：n = 135
输出：110
解释：从 1 到 135 总共有 110 个整数是特殊整数。
不特殊的部分数字为：22 ，114 和 131 。
```

**提示：**

- `1 <= n <= 2 * 109`

## English Statement

We call a positive integer **special** if all of its digits are **distinct**.

Given a **positive** integer `n`, return *the number of special integers that belong to the interval* `[1, n]`.

**Example 1:**

```
Input: n = 20
Output: 19
Explanation: All the integers from 1 to 20, except 11, are special. Thus, there are 19 special integers.
```

**Example 2:**

```
Input: n = 5
Output: 5
Explanation: All the integers from 1 to 5 are special.
```

**Example 3:**

```
Input: n = 135
Output: 110
Explanation: There are 110 integers from 1 to 135 that are special.
Some of the integers that are not special are: 22, 114, and 131.
```

**Constraints:**

- `1 <= n <= 2 * 109`

## Hints

- Try to think of dynamic programming.
- Use the idea of digit dynamic programming to build the numbers, in addition to a bitmask that will tell which digits you have used so far on the number that you are building.

## Similar Questions

- [统计各位数字都不同的数字个数](https://leetcode.cn/problems/count-numbers-with-unique-digits/) (Medium)
- [字典序的第K小数字](https://leetcode.cn/problems/k-th-smallest-in-lexicographical-order/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countSpecialNumbers(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countSpecialNumbers(int n) {
        
    }
};
```
