---
id: "2048"
slug: "next-greater-numerically-balanced-number"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","math","backtracking","counting","enumeration"]
ac_rate: 60.68072136144272
likes: 98
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/next-greater-numerically-balanced-number/"
leetcode_com_url: "https://leetcode.com/problems/next-greater-numerically-balanced-number/"
---

# 2048. 下一个更大的数值平衡数 / Next Greater Numerically Balanced Number

## 中文题目

如果整数 `x` 满足：对于每个数位 `d` ，这个数位 **恰好** 在 `x` 中出现 `d` 次。那么整数 `x` 就是一个 **数值平衡数** 。

给你一个整数 `n` ，请你返回 **严格大于** `n` 的 **最小数值平衡数** 。

**示例 1：**

```
输入：n = 1
输出：22
解释：
22 是一个数值平衡数，因为：
- 数字 2 出现 2 次 
这也是严格大于 1 的最小数值平衡数。
```

**示例 2：**

```
输入：n = 1000
输出：1333
解释：
1333 是一个数值平衡数，因为：
- 数字 1 出现 1 次。
- 数字 3 出现 3 次。 
这也是严格大于 1000 的最小数值平衡数。
注意，1022 不能作为本输入的答案，因为数字 0 的出现次数超过了 0 。
```

**示例 3：**

```
输入：n = 3000
输出：3133
解释：
3133 是一个数值平衡数，因为：
- 数字 1 出现 1 次。
- 数字 3 出现 3 次。 
这也是严格大于 3000 的最小数值平衡数。
```

**提示：**

- `0 <= n <= 106`

## English Statement

An integer `x` is **numerically balanced** if for every digit `d` in the number `x`, there are **exactly** `d` occurrences of that digit in `x`.

Given an integer `n`, return *the **smallest numerically balanced** number **strictly greater** than* `n`*.*

**Example 1:**

```
Input: n = 1
Output: 22
Explanation: 
22 is numerically balanced since:
- The digit 2 occurs 2 times. 
It is also the smallest numerically balanced number strictly greater than 1.
```

**Example 2:**

```
Input: n = 1000
Output: 1333
Explanation: 
1333 is numerically balanced since:
- The digit 1 occurs 1 time.
- The digit 3 occurs 3 times. 
It is also the smallest numerically balanced number strictly greater than 1000.
Note that 1022 cannot be the answer because 0 appeared more than 0 times.
```

**Example 3:**

```
Input: n = 3000
Output: 3133
Explanation: 
3133 is numerically balanced since:
- The digit 1 occurs 1 time.
- The digit 3 occurs 3 times.
It is also the smallest numerically balanced number strictly greater than 3000.
```

**Constraints:**

- `0 <= n <= 106`

## Hints

- How far away can the next greater numerically balanced number be from n?
- With the given constraints, what is the largest numerically balanced number?

## Similar Questions

- [查询网格图中每一列的宽度](https://leetcode.cn/problems/find-the-width-of-columns-of-a-grid/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def nextBeautifulNumber(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int nextBeautifulNumber(int n) {
        
    }
};
```
