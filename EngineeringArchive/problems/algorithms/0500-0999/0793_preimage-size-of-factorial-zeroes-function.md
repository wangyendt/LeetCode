---
id: "793"
slug: "preimage-size-of-factorial-zeroes-function"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","binary-search"]
ac_rate: 49.208639384400136
likes: 227
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/preimage-size-of-factorial-zeroes-function/"
leetcode_com_url: "https://leetcode.com/problems/preimage-size-of-factorial-zeroes-function/"
---

# 793. 阶乘函数后 K 个零 / Preimage Size of Factorial Zeroes Function

## 中文题目

`f(x)` 是 `x!` 末尾是 0 的数量。回想一下 `x! = 1 * 2 * 3 * ... * x`，且 `0! = 1` 。

- 例如， `f(3) = 0` ，因为 `3! = 6` 的末尾没有 0 ；而 `f(11) = 2` ，因为 `11!= 39916800` 末端有 2 个 0 。

给定 `k`，找出返回能满足 `f(x) = k` 的非负整数 `x` 的数量。

**示例 1：**

```
输入：k = 0
输出：5
解释：0!, 1!, 2!, 3!, 和 4! 均符合 k = 0 的条件。
```

**示例 2：**

```
输入：k = 5
输出：0
解释：没有匹配到这样的 x!，符合 k = 5 的条件。
```

**示例 3:**

```
输入: k = 3
输出: 5
```

**提示:**

- `0 <= k <= 109`

## English Statement

Let `f(x)` be the number of zeroes at the end of `x!`. Recall that `x! = 1 * 2 * 3 * ... * x` and by convention, `0! = 1`.

- For example, `f(3) = 0` because `3! = 6` has no zeroes at the end, while `f(11) = 2` because `11! = 39916800` has two zeroes at the end.

Given an integer `k`, return the number of non-negative integers `x` have the property that `f(x) = k`.

**Example 1:**

```
Input: k = 0
Output: 5
Explanation: 0!, 1!, 2!, 3!, and 4! end with k = 0 zeroes.
```

**Example 2:**

```
Input: k = 5
Output: 0
Explanation: There is no x such that x! ends in k = 5 zeroes.
```

**Example 3:**

```
Input: k = 3
Output: 5
```

**Constraints:**

- `0 <= k <= 109`

## Hints

_No hints available._

## Similar Questions

- [阶乘后的零](https://leetcode.cn/problems/factorial-trailing-zeroes/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def preimageSizeFZF(self, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int preimageSizeFZF(int k) {
        
    }
};
```
