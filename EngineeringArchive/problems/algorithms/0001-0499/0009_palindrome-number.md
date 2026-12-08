---
id: "9"
slug: "palindrome-number"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 56.16072138900853
likes: 3228
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/palindrome-number/"
leetcode_com_url: "https://leetcode.com/problems/palindrome-number/"
---

# 9. 回文数 / Palindrome Number

## 中文题目

给你一个整数 `x` ，如果 `x` 是一个回文整数，返回 `true` ；否则，返回 `false` 。

回文数是指正序（从左向右）和倒序（从右向左）读都是一样的整数。

- 例如，`121` 是回文，而 `123` 不是。

**示例 1：**

```
输入：x = 121
输出：true
```

**示例 2：**

```
输入：x = -121
输出：false
解释：从左向右读, 为 -121 。 从右向左读, 为 121- 。因此它不是一个回文数。
```

**示例 3：**

```
输入：x = 10
输出：false
解释：从右向左读, 为 01 。因此它不是一个回文数。
```

**提示：**

- `-231 <= x <= 231 - 1`

**进阶：**你能不将整数转为字符串来解决这个问题吗？

## English Statement

Given an integer `x`, return `true` if `x` is a **palindrome**, and `false` otherwise.

**Example 1:**

```
Input: x = 121
Output: true
Explanation: 121 reads as 121 from left to right and from right to left.
```

**Example 2:**

```
Input: x = -121
Output: false
Explanation: From left to right, it reads -121. From right to left, it becomes 121-. Therefore it is not a palindrome.
```

**Example 3:**

```
Input: x = 10
Output: false
Explanation: Reads 01 from right to left. Therefore it is not a palindrome.
```

**Constraints:**

- `-231 <= x <= 231 - 1`

**Follow up:** Could you solve it without converting the integer to a string?

## Hints

- Beware of overflow when you reverse the integer.

## Similar Questions

- [回文链表](https://leetcode.cn/problems/palindrome-linked-list/) (Easy)
- [找到指定长度的回文数](https://leetcode.cn/problems/find-palindrome-with-fixed-length/) (Medium)
- [严格回文的数字](https://leetcode.cn/problems/strictly-palindromic-number/) (Medium)
- [统计对称整数的数目](https://leetcode.cn/problems/count-symmetric-integers/) (Easy)
- [统计好整数的数目](https://leetcode.cn/problems/find-the-count-of-good-integers/) (Hard)
- [找出最大的 N 位 K 回文数](https://leetcode.cn/problems/find-the-largest-palindrome-divisible-by-k/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def isPalindrome(self, x: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isPalindrome(int x) {
        
    }
};
```
