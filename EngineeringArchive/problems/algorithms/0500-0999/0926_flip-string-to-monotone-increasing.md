---
id: "926"
slug: "flip-string-to-monotone-increasing"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 64.1245957163282
likes: 394
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/flip-string-to-monotone-increasing/"
leetcode_com_url: "https://leetcode.com/problems/flip-string-to-monotone-increasing/"
---

# 926. 将字符串翻转到单调递增 / Flip String to Monotone Increasing

## 中文题目

如果一个二进制字符串，是以一些 `0`（可能没有 `0`）后面跟着一些 `1`（也可能没有 `1`）的形式组成的，那么该字符串是 **单调递增** 的。

给你一个二进制字符串 `s`，你可以将任何 `0` 翻转为 `1` 或者将 `1` 翻转为 `0` 。

返回使 `s` 单调递增的最小翻转次数。

**示例 1：**

```
输入：s = "00110"
输出：1
解释：翻转最后一位得到 00111.
```

**示例 2：**

```
输入：s = "010110"
输出：2
解释：翻转得到 011111，或者是 000111。
```

**示例 3：**

```
输入：s = "00011000"
输出：2
解释：翻转得到 00000000。
```

**提示：**

- `1 <= s.length <= 105`
- `s[i]` 为 `'0'` 或 `'1'`

## English Statement

A binary string is monotone increasing if it consists of some number of `0`'s (possibly none), followed by some number of `1`'s (also possibly none).

You are given a binary string `s`. You can flip `s[i]` changing it from `0` to `1` or from `1` to `0`.

Return *the minimum number of flips to make* `s` *monotone increasing*.

**Example 1:**

```
Input: s = "00110"
Output: 1
Explanation: We flip the last digit to get 00111.
```

**Example 2:**

```
Input: s = "010110"
Output: 2
Explanation: We flip to get 011111, or alternatively 000111.
```

**Example 3:**

```
Input: s = "00011000"
Output: 2
Explanation: We flip to get 00000000.
```

**Constraints:**

- `1 <= s.length <= 105`
- `s[i]` is either `'0'` or `'1'`.

## Hints

_No hints available._

## Similar Questions

- [使所有字符相等的最小成本](https://leetcode.cn/problems/minimum-cost-to-make-all-characters-equal/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minFlipsMonoIncr(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minFlipsMonoIncr(string s) {
        
    }
};
```
