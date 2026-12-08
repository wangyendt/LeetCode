---
id: "1447"
slug: "simplified-fractions"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","string","greatest-common-divisor","number-theory","euclidean-algorithm"]
ac_rate: 68.04659471749369
likes: 103
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/simplified-fractions/"
leetcode_com_url: "https://leetcode.com/problems/simplified-fractions/"
---

# 1447. 最简分数 / Simplified Fractions

## 中文题目

给你一个整数 `n` ，请你返回所有 0 到 1 之间（不包括 0 和 1）满足分母小于等于 `n` 的 **最简** 分数 。分数可以以 **任意** 顺序返回。

**示例 1：**

```
输入：n = 2
输出：["1/2"]
解释："1/2" 是唯一一个分母小于等于 2 的最简分数。
```

**示例 2：**

```
输入：n = 3
输出：["1/2","1/3","2/3"]
```

**示例 3：**

```
输入：n = 4
输出：["1/2","1/3","1/4","2/3","3/4"]
解释："2/4" 不是最简分数，因为它可以化简为 "1/2" 。
```

**示例 4：**

```
输入：n = 1
输出：[]
```

**提示：**

- `1 <= n <= 100`

## English Statement

Given an integer `n`, return *a list of all **simplified** fractions between* `0` *and* `1` *(exclusive) such that the denominator is less-than-or-equal-to* `n`. You can return the answer in **any order**.

**Example 1:**

```
Input: n = 2
Output: ["1/2"]
Explanation: "1/2" is the only unique fraction with a denominator less-than-or-equal-to 2.
```

**Example 2:**

```
Input: n = 3
Output: ["1/2","1/3","2/3"]
```

**Example 3:**

```
Input: n = 4
Output: ["1/2","1/3","1/4","2/3","3/4"]
Explanation: "2/4" is not a simplified fraction because it can be simplified to "1/2".
```

**Constraints:**

- `1 <= n <= 100`

## Hints

- A fraction is fully simplified if there is no integer that divides cleanly into the numerator and denominator.
- In other words the greatest common divisor of the numerator and the denominator of a simplified fraction is 1.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def simplifiedFractions(self, n: int) -> List[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> simplifiedFractions(int n) {
        
    }
};
```
