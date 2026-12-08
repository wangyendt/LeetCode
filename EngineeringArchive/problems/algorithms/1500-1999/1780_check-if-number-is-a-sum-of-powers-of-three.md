---
id: "1780"
slug: "check-if-number-is-a-sum-of-powers-of-three"
difficulty: "Medium"
category: "Algorithms"
tags: ["math"]
ac_rate: 75.18430831934788
likes: 154
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-number-is-a-sum-of-powers-of-three/"
leetcode_com_url: "https://leetcode.com/problems/check-if-number-is-a-sum-of-powers-of-three/"
---

# 1780. 判断一个数字是否可以表示成三的幂的和 / Check if Number is a Sum of Powers of Three

## 中文题目

给你一个整数 `n` ，如果你可以将 `n` 表示成若干个不同的三的幂之和，请你返回 `true` ，否则请返回 `false` 。

对于一个整数 `y` ，如果存在整数 `x` 满足 `y == 3x` ，我们称这个整数 `y` 是三的幂。

**示例 1：**

```
输入：n = 12
输出：true
解释：12 = 31 + 32
```

**示例 2：**

```
输入：n = 91
输出：true
解释：91 = 30 + 32 + 34
```

**示例 3：**

```
输入：n = 21
输出：false
```

**提示：**

- `1 <= n <= 107`

## English Statement

Given an integer `n`, return `true` *if it is possible to represent* `n` *as the sum of distinct powers of three.* Otherwise, return `false`.

An integer `y` is a power of three if there exists an integer `x` such that `y == 3x`.

**Example 1:**

```
Input: n = 12
Output: true
Explanation: 12 = 31 + 32
```

**Example 2:**

```
Input: n = 91
Output: true
Explanation: 91 = 30 + 32 + 34
```

**Example 3:**

```
Input: n = 21
Output: false
```

**Constraints:**

- `1 <= n <= 107`

## Hints

- Let's note that the maximum power of 3 you'll use in your soln is 3^16
- The number can not be represented as a sum of powers of 3 if it's ternary presentation has a 2 in it

## Similar Questions

- [3 的幂](https://leetcode.cn/problems/power-of-three/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def checkPowersOfThree(self, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkPowersOfThree(int n) {
        
    }
};
```
