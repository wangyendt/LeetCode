---
id: "2719"
slug: "count-of-integers"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","string","dynamic-programming"]
ac_rate: 54.47492380160709
likes: 124
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-of-integers/"
leetcode_com_url: "https://leetcode.com/problems/count-of-integers/"
---

# 2719. 统计整数数目 / Count of Integers

## 中文题目

给你两个数字字符串 `num1` 和 `num2` ，以及两个整数 `max_sum` 和 `min_sum` 。如果一个整数 `x` 满足以下条件，我们称它是一个好整数：

- `num1 <= x <= num2`
- `min_sum <= digit_sum(x) <= max_sum`.

请你返回好整数的数目。答案可能很大，请返回答案对 `109 + 7` 取余后的结果。

注意，`digit_sum(x)` 表示 `x` 各位数字之和。

**示例 1：**

```
输入：num1 = "1", num2 = "12", min_sum = 1, max_sum = 8
输出：11
解释：总共有 11 个整数的数位和在 1 到 8 之间，分别是 1,2,3,4,5,6,7,8,10,11 和 12 。所以我们返回 11 。
```

**示例 2：**

```
输入：num1 = "1", num2 = "5", min_sum = 1, max_sum = 5
输出：5
解释：数位和在 1 到 5 之间的 5 个整数分别为 1,2,3,4 和 5 。所以我们返回 5 。
```

**提示：**

- `1 <= num1 <= num2 <= 1022`
- `1 <= min_sum <= max_sum <= 400`

## English Statement

You are given two numeric strings `num1` and `num2` and two integers `max_sum` and `min_sum`. We denote an integer `x` to be *good* if:

- `num1 <= x <= num2`
- `min_sum <= digit_sum(x) <= max_sum`.

Return *the number of good integers*. Since the answer may be large, return it modulo `109 + 7`.

Note that `digit_sum(x)` denotes the sum of the digits of `x`.

**Example 1:**

```
Input: num1 = "1", num2 = "12", min_sum = 1, max_sum = 8
Output: 11
Explanation: There are 11 integers whose sum of digits lies between 1 and 8 are 1,2,3,4,5,6,7,8,10,11, and 12. Thus, we return 11.
```

**Example 2:**

```
Input: num1 = "1", num2 = "5", min_sum = 1, max_sum = 5
Output: 5
Explanation: The 5 integers whose sum of digits lies between 1 and 5 are 1,2,3,4, and 5. Thus, we return 5.
```

**Constraints:**

- `1 <= num1 <= num2 <= 1022`
- `1 <= min_sum <= max_sum <= 400`

## Hints

- Let f(n, l, r) denotes the number of integers from 1 to n with the sum of digits between l and r.
- The answer is f(num2, min\_sum, max\_sum) - f(num1-1, min\_sum, max\_sum).
- You can calculate f(n, l, r) using digit dp.

## Similar Questions

- [统计逐位非递减的整数](https://leetcode.cn/problems/count-numbers-with-non-decreasing-digits/) (Hard)
- [统计偶好数](https://leetcode.cn/problems/count-evenly-good-integers/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def count(self, num1: str, num2: str, min_sum: int, max_sum: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int count(string num1, string num2, int min_sum, int max_sum) {
        
    }
};
```
