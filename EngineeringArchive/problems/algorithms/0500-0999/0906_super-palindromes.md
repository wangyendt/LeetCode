---
id: "906"
slug: "super-palindromes"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","string","enumeration"]
ac_rate: 37.04515563349408
likes: 70
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/super-palindromes/"
leetcode_com_url: "https://leetcode.com/problems/super-palindromes/"
---

# 906. 超级回文数 / Super Palindromes

## 中文题目

如果一个正整数自身是回文数，而且它也是一个回文数的平方，那么我们称这个数为 **超级回文数** 。

现在，给你两个以字符串形式表示的正整数 left 和 right ，统计并返回区间 `[left, right]` 中的 **超级回文数** 的数目。

**示例 1：**

```
输入：left = "4", right = "1000"
输出：4
解释：4、9、121 和 484 都是超级回文数。
注意 676 不是超级回文数：26 * 26 = 676 ，但是 26 不是回文数。
```

**示例 2：**

```
输入：left = "1", right = "2"
输出：1
```

**提示：**

- `1 <= left.length, right.length <= 18`
- `left` 和 `right` 仅由数字（0 - 9）组成。
- `left` 和 `right` 不含前导零。
- `left` 和 `right` 表示的整数在区间 `[1, 1018 - 1]` 内。
- `left` 小于等于 `right` 。

## English Statement

Let's say a positive integer is a **super-palindrome** if it is a palindrome, and it is also the square of a palindrome.

Given two positive integers `left` and `right` represented as strings, return *the number of **super-palindromes** integers in the inclusive range* `[left, right]`.

**Example 1:**

```
Input: left = "4", right = "1000"
Output: 4
Explanation: 4, 9, 121, and 484 are superpalindromes.
Note that 676 is not a superpalindrome: 26 * 26 = 676, but 26 is not a palindrome.
```

**Example 2:**

```
Input: left = "1", right = "2"
Output: 1
```

**Constraints:**

- `1 <= left.length, right.length <= 18`
- `left` and `right` consist of only digits.
- `left` and `right` cannot have leading zeros.
- `left` and `right` represent integers in the range `[1, 1018 - 1]`.
- `left` is less than or equal to `right`.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def superpalindromesInRange(self, left: str, right: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int superpalindromesInRange(string left, string right) {
        
    }
};
```
