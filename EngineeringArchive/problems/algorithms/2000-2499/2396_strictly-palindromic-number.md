---
id: "2396"
slug: "strictly-palindromic-number"
difficulty: "Medium"
category: "Algorithms"
tags: ["brainteaser","math","two-pointers"]
ac_rate: 87.27248804876979
likes: 38
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/strictly-palindromic-number/"
leetcode_com_url: "https://leetcode.com/problems/strictly-palindromic-number/"
---

# 2396. 严格回文的数字 / Strictly Palindromic Number

## 中文题目

如果一个整数 `n` 在 `b` 进制下（`b` 为 `2` 到 `n - 2` 之间的所有整数）对应的字符串 **全部** 都是 **回文的** ，那么我们称这个数 `n` 是 **严格回文** 的。

给你一个整数 `n` ，如果 `n` 是 **严格回文** 的，请返回 `true` ，否则返回 `false` 。

如果一个字符串从前往后读和从后往前读完全相同，那么这个字符串是 **回文的** 。

**示例 1：**

```
输入：n = 9
输出：false
解释：在 2 进制下：9 = 1001 ，是回文的。
在 3 进制下：9 = 100 ，不是回文的。
所以，9 不是严格回文数字，我们返回 false 。
注意在 4, 5, 6 和 7 进制下，n = 9 都不是回文的。
```

**示例 2：**

```
输入：n = 4
输出：false
解释：我们只考虑 2 进制：4 = 100 ，不是回文的。
所以我们返回 false 。
```

**提示：**

- `4 <= n <= 105`

## English Statement

An integer `n` is **strictly palindromic** if, for **every** base `b` between `2` and `n - 2` (**inclusive**), the string representation of the integer `n` in base `b` is **palindromic**.

Given an integer `n`, return `true` *if* `n` *is **strictly palindromic** and* `false` *otherwise*.

A string is **palindromic** if it reads the same forward and backward.

**Example 1:**

```
Input: n = 9
Output: false
Explanation: In base 2: 9 = 1001 (base 2), which is palindromic.
In base 3: 9 = 100 (base 3), which is not palindromic.
Therefore, 9 is not strictly palindromic so we return false.
Note that in bases 4, 5, 6, and 7, n = 9 is also not palindromic.
```

**Example 2:**

```
Input: n = 4
Output: false
Explanation: We only consider base 2: 4 = 100 (base 2), which is not palindromic.
Therefore, we return false.

```

**Constraints:**

- `4 <= n <= 105`

## Hints

- Consider the representation of the given number in the base n - 2.
- The number n in base (n - 2) is always 12, which is not palindromic.

## Similar Questions

- [回文数](https://leetcode.cn/problems/palindrome-number/) (Easy)
- [石子游戏](https://leetcode.cn/problems/stone-game/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def isStrictlyPalindromic(self, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isStrictlyPalindromic(int n) {
        
    }
};
```
