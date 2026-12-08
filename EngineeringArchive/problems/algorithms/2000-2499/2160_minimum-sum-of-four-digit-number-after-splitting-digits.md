---
id: "2160"
slug: "minimum-sum-of-four-digit-number-after-splitting-digits"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","math","sorting"]
ac_rate: 81.04782756175028
likes: 44
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-sum-of-four-digit-number-after-splitting-digits/"
leetcode_com_url: "https://leetcode.com/problems/minimum-sum-of-four-digit-number-after-splitting-digits/"
---

# 2160. 拆分数位后四位数字的最小和 / Minimum Sum of Four Digit Number After Splitting Digits

## 中文题目

给你一个四位 **正** 整数 `num` 。请你使用 `num` 中的 **数位** ，将 `num` 拆成两个新的整数 `new1` 和 `new2` 。`new1` 和 `new2` 中可以有 **前导 0** ，且 `num` 中 **所有** 数位都必须使用。

- 比方说，给你 `num = 2932` ，你拥有的数位包括：两个 `2` ，一个 `9` 和一个 `3` 。一些可能的 `[new1, new2]` 数对为 `[22, 93]`，`[23, 92]`，`[223, 9]` 和 `[2, 329]` 。

请你返回可以得到的 `new1` 和 `new2` 的 **最小** 和。

**示例 1：**

```
输入：num = 2932
输出：52
解释：可行的 [new1, new2] 数对为 [29, 23] ，[223, 9] 等等。
最小和为数对 [29, 23] 的和：29 + 23 = 52 。
```

**示例 2：**

```
输入：num = 4009
输出：13
解释：可行的 [new1, new2] 数对为 [0, 49] ，[490, 0] 等等。
最小和为数对 [4, 9] 的和：4 + 9 = 13 。
```

**提示：**

- `1000 <= num <= 9999`

## English Statement

You are given a **positive** integer `num` consisting of exactly four digits. Split `num` into two new integers `new1` and `new2` by using the **digits** found in `num`. **Leading zeros** are allowed in `new1` and `new2`, and **all** the digits found in `num` must be used.

- For example, given `num = 2932`, you have the following digits: two `2`'s, one `9` and one `3`. Some of the possible pairs `[new1, new2]` are `[22, 93]`, `[23, 92]`, `[223, 9]` and `[2, 329]`.

Return *the **minimum** possible sum of* `new1` *and* `new2`.

**Example 1:**

```
Input: num = 2932
Output: 52
Explanation: Some possible pairs [new1, new2] are [29, 23], [223, 9], etc.
The minimum sum can be obtained by the pair [29, 23]: 29 + 23 = 52.
```

**Example 2:**

```
Input: num = 4009
Output: 13
Explanation: Some possible pairs [new1, new2] are [0, 49], [490, 0], etc. 
The minimum sum can be obtained by the pair [4, 9]: 4 + 9 = 13.
```

**Constraints:**

- `1000 <= num <= 9999`

## Hints

- Notice that the most optimal way to obtain the minimum possible sum using 4 digits is by summing up two 2-digit numbers.
- We can use the two smallest digits out of the four as the digits found in the tens place respectively.
- Similarly, we use the final 2 larger digits as the digits found in the ones place.

## Similar Questions

- [各位相加](https://leetcode.cn/problems/add-digits/) (Easy)
- [数组元素和与数字和的绝对差](https://leetcode.cn/problems/difference-between-element-sum-and-digit-sum-of-an-array/) (Easy)
- [交替数字和](https://leetcode.cn/problems/alternating-digit-sum/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minimumSum(self, num: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumSum(int num) {
        
    }
};
```
