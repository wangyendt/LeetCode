---
id: "3272"
slug: "find-the-count-of-good-integers"
difficulty: "Hard"
category: "Algorithms"
tags: ["hash-table","math","combinatorics","enumeration"]
ac_rate: 73.41230198373056
likes: 35
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-count-of-good-integers/"
leetcode_com_url: "https://leetcode.com/problems/find-the-count-of-good-integers/"
---

# 3272. 统计好整数的数目 / Find the Count of Good Integers

## 中文题目

给你两个 **正** 整数 `n` 和 `k` 。

如果一个整数 `x` 满足以下条件，那么它被称为 **k** **回文** 整数 。

- `x` 是一个 回文整数 。
- `x` 能被 `k` 整除。

如果一个整数的数位重新排列后能得到一个 **k 回文整数** ，那么我们称这个整数为 **好** 整数。比方说，`k = 2` ，那么 2020 可以重新排列得到 2002 ，2002 是一个 k 回文串，所以 2020 是一个好整数。而 1010 无法重新排列数位得到一个 k 回文整数。

请你返回 `n` 个数位的整数中，有多少个 **好** 整数。

**注意** ，任何整数在重新排列数位之前或者之后 **都不能** 有前导 0 。比方说 1010 不能重排列得到 101 。

**示例 1：**

**输入：**n = 3, k = 5

**输出：**27

**解释：**

部分好整数如下：

- 551 ，因为它可以重排列得到 515 。
- 525 ，因为它已经是一个 k 回文整数。

**示例 2：**

**输入：**n = 1, k = 4

**输出：**2

**解释：**

两个好整数分别是 4 和 8 。

**示例 3：**

**输入：**n = 5, k = 6

**输出：**2468

**提示：**

- `1 <= n <= 10`
- `1 <= k <= 9`

## English Statement

You are given two **positive** integers `n` and `k`.

An integer `x` is called **k-palindromic** if:

- `x` is a palindrome.
- `x` is divisible by `k`.

An integer is called **good** if its digits can be *rearranged* to form a **k-palindromic** integer. For example, for `k = 2`, 2020 can be rearranged to form the *k-palindromic* integer 2002, whereas 1010 cannot be rearranged to form a *k-palindromic* integer.

Return the count of **good** integers containing `n` digits.

**Note** that *any* integer must **not** have leading zeros, **neither** before **nor** after rearrangement. For example, 1010 *cannot* be rearranged to form 101.

**Example 1:**

**Input:** n = 3, k = 5

**Output:** 27

**Explanation:**

*Some* of the good integers are:

- 551 because it can be rearranged to form 515.
- 525 because it is already k-palindromic.

**Example 2:**

**Input:** n = 1, k = 4

**Output:** 2

**Explanation:**

The two good integers are 4 and 8.

**Example 3:**

**Input:** n = 5, k = 6

**Output:** 2468

**Constraints:**

- `1 <= n <= 10`
- `1 <= k <= 9`

## Hints

- How to generate all K-palindromic strings of length `n`? Do we need to go through all `n` digits?
- Use permutations to calculate the number of possible rearrangements.

## Similar Questions

- [回文数](https://leetcode.cn/problems/palindrome-number/) (Easy)
- [寻找最近的回文数](https://leetcode.cn/problems/find-the-closest-palindrome/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countGoodIntegers(self, n: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countGoodIntegers(int n, int k) {
        
    }
};
```
