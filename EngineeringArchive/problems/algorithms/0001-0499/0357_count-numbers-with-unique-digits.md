---
id: "357"
slug: "count-numbers-with-unique-digits"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","dynamic-programming","backtracking"]
ac_rate: 60.97191933112173
likes: 378
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-numbers-with-unique-digits/"
leetcode_com_url: "https://leetcode.com/problems/count-numbers-with-unique-digits/"
---

# 357. 统计各位数字都不同的数字个数 / Count Numbers with Unique Digits

## 中文题目

给你一个整数 `n` ，统计并返回各位数字都不同的数字 `x` 的个数，其中 `0 <= x < 10n`<sup> </sup>。

**示例 1：**

```
输入：n = 2
输出：91
解释：答案应为除去 11、22、33、44、55、66、77、88、99 外，在 0 ≤ x < 100 范围内的所有数字。 
```

**示例 2：**

```
输入：n = 0
输出：1
```

**提示：**

- `0 <= n <= 8`

## English Statement

Given an integer `n`, return the count of all numbers with unique digits, `x`, where `0 <= x < 10n`.

**Example 1:**

```
Input: n = 2
Output: 91
Explanation: The answer should be the total numbers in the range of 0 ≤ x < 100, excluding 11,22,33,44,55,66,77,88,99
```

**Example 2:**

```
Input: n = 0
Output: 1
```

**Constraints:**

- `0 <= n <= 8`

## Hints

- A direct way is to use the backtracking approach.
- Backtracking should contains three states which are (the current number, number of steps to get that number and a bitmask which represent which number is marked as visited so far in the current number). Start with state (0,0,0) and count all valid number till we reach number of steps equals to 10<sup>n</sup>.
- This problem can also be solved using a dynamic programming approach and some knowledge of combinatorics.
- Let f(k) = count of numbers with unique digits with length equals k.
- f(1) = 10, ..., f(k) = 9 \* 9 \* 8 \* ... (9 - k + 2) \[The first factor is 9 because a number cannot start with 0\].

## Similar Questions

- [统计特殊整数](https://leetcode.cn/problems/count-special-integers/) (Hard)
- [统计各位数字都不同的数字个数 II](https://leetcode.cn/problems/count-numbers-with-unique-digits-ii/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countNumbersWithUniqueDigits(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countNumbersWithUniqueDigits(int n) {
        
    }
};
```
