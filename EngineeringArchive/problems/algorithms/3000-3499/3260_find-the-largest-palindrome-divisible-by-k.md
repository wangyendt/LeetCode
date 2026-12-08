---
id: "3260"
slug: "find-the-largest-palindrome-divisible-by-k"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","math","string","dynamic-programming","number-theory"]
ac_rate: 30.37192247249869
likes: 12
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-largest-palindrome-divisible-by-k/"
leetcode_com_url: "https://leetcode.com/problems/find-the-largest-palindrome-divisible-by-k/"
---

# 3260. 找出最大的 N 位 K 回文数 / Find the Largest Palindrome Divisible by K

## 中文题目

给你两个 **正整数** `n` 和 `k`。

如果整数 `x` 满足以下全部条件，则该整数是一个 **k 回文数**：

- `x` 是一个 回文数。
- `x` 可以被 `k` 整除。

以字符串形式返回 **最大的**  `n` 位 **k 回文数**。

**注意**，该整数 **不** 含前导零。

**示例 1：**

**输入：** n = 3, k = 5

**输出：** "595"

**解释：**

595 是最大的 3 位 k 回文数。

**示例 2：**

**输入：** n = 1, k = 4

**输出：** "8"

**解释：**

1 位 k 回文数只有 4 和 8。

**示例 3：**

**输入：** n = 5, k = 6

**输出：** "89898"

**提示：**

- `1 <= n <= 105`
- `1 <= k <= 9`

## English Statement

You are given two **positive** integers `n` and `k`.

An integer `x` is called **k-palindromic** if:

- `x` is a palindrome.
- `x` is divisible by `k`.

Return the **largest** integer having `n` digits (as a string) that is **k-palindromic**.

**Note** that the integer must **not** have leading zeros.

**Example 1:**

**Input:** n = 3, k = 5

**Output:** "595"

**Explanation:**

595 is the largest k-palindromic integer with 3 digits.

**Example 2:**

**Input:** n = 1, k = 4

**Output:** "8"

**Explanation:**

4 and 8 are the only k-palindromic integers with 1 digit.

**Example 3:**

**Input:** n = 5, k = 6

**Output:** "89898"

**Constraints:**

- `1 <= n <= 105`
- `1 <= k <= 9`

## Hints

- It must have a solution since we can have all digits equal to `k`.
- Use string dp, store modulus along with length of number currently formed.
- Is it possible to solve greedily using divisibility rules?

## Similar Questions

- [回文数](https://leetcode.cn/problems/palindrome-number/) (Easy)
- [寻找最近的回文数](https://leetcode.cn/problems/find-the-closest-palindrome/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def largestPalindrome(self, n: int, k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string largestPalindrome(int n, int k) {
        
    }
};
```
