---
id: "2485"
slug: "find-the-pivot-integer"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","prefix-sum"]
ac_rate: 77.39678452233724
likes: 82
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-the-pivot-integer/"
leetcode_com_url: "https://leetcode.com/problems/find-the-pivot-integer/"
---

# 2485. 找出中枢整数 / Find the Pivot Integer

## 中文题目

给你一个正整数 `n` ，找出满足下述条件的 **中枢整数** `x` ：

- `1` 和 `x` 之间的所有元素之和等于 `x` 和 `n` 之间所有元素之和。

返回中枢整数 `x` 。如果不存在中枢整数，则返回 `-1` 。题目保证对于给定的输入，至多存在一个中枢整数。

**示例 1：**

```
输入：n = 8
输出：6
解释：6 是中枢整数，因为 1 + 2 + 3 + 4 + 5 + 6 = 6 + 7 + 8 = 21 。
```

**示例 2：**

```
输入：n = 1
输出：1
解释：1 是中枢整数，因为 1 = 1 。
```

**示例 3：**

```
输入：n = 4
输出：-1
解释：可以证明不存在满足题目要求的整数。
```

**提示：**

- `1 <= n <= 1000`

## English Statement

Given a positive integer `n`, find the **pivot integer** `x` such that:

- The sum of all elements between `1` and `x` inclusively equals the sum of all elements between `x` and `n` inclusively.

Return *the pivot integer* `x`. If no such integer exists, return `-1`. It is guaranteed that there will be at most one pivot index for the given input.

**Example 1:**

```
Input: n = 8
Output: 6
Explanation: 6 is the pivot integer since: 1 + 2 + 3 + 4 + 5 + 6 = 6 + 7 + 8 = 21.
```

**Example 2:**

```
Input: n = 1
Output: 1
Explanation: 1 is the pivot integer since: 1 = 1.
```

**Example 3:**

```
Input: n = 4
Output: -1
Explanation: It can be proved that no such integer exist.
```

**Constraints:**

- `1 <= n <= 1000`

## Hints

- Can you use brute force to check every number from 1 to n if any of them is the pivot integer?
- If you know the sum of \[1: pivot\], how can you efficiently calculate the sum of the other parts?

## Similar Questions

- [灯泡开关](https://leetcode.cn/problems/bulb-switcher/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def pivotInteger(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int pivotInteger(int n) {
        
    }
};
```
