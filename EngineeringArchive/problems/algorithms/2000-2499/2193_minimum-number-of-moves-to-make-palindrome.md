---
id: "2193"
slug: "minimum-number-of-moves-to-make-palindrome"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","binary-indexed-tree","two-pointers","string"]
ac_rate: 52.425994044491155
likes: 70
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-moves-to-make-palindrome/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-moves-to-make-palindrome/"
---

# 2193. 得到回文串的最少操作次数 / Minimum Number of Moves to Make Palindrome

## 中文题目

给你一个只包含小写英文字母的字符串 `s` 。

每一次 **操作** ，你可以选择 `s` 中两个 **相邻** 的字符，并将它们交换。

请你返回将 `s` 变成回文串的 **最少操作次数** 。

**注意** ，输入数据会确保 `s` 一定能变成一个回文串。

**示例 1：**

```
输入：s = "aabb"
输出：2
解释：
我们可以将 s 变成 2 个回文串，"abba" 和 "baab" 。
- 我们可以通过 2 次操作得到 "abba" ："aabb" -> "abab" -> "abba" 。
- 我们可以通过 2 次操作得到 "baab" ："aabb" -> "abab" -> "baab" 。
因此，得到回文串的最少总操作次数为 2 。
```

**示例 2：**

```
输入：s = "letelt"
输出：2
解释：
通过 2 次操作从 s 能得到回文串 "lettel" 。
其中一种方法是："letelt" -> "letetl" -> "lettel" 。
其他回文串比方说 "tleelt" 也可以通过 2 次操作得到。
可以证明少于 2 次操作，无法得到回文串。
```

**提示：**

- `1 <= s.length <= 2000`
- `s` 只包含小写英文字母。
- `s` 可以通过有限次操作得到一个回文串。

## English Statement

You are given a string `s` consisting only of lowercase English letters.

In one **move**, you can select any two **adjacent** characters of `s` and swap them.

Return *the **minimum number of moves** needed to make* `s` *a palindrome*.

**Note** that the input will be generated such that `s` can always be converted to a palindrome.

**Example 1:**

```
Input: s = "aabb"
Output: 2
Explanation:
We can obtain two palindromes from s, "abba" and "baab". 
- We can obtain "abba" from s in 2 moves: "aabb" -> "abab" -> "abba".
- We can obtain "baab" from s in 2 moves: "aabb" -> "abab" -> "baab".
Thus, the minimum number of moves needed to make s a palindrome is 2.
```

**Example 2:**

```
Input: s = "letelt"
Output: 2
Explanation:
One of the palindromes we can obtain from s in 2 moves is "lettel".
One of the ways we can obtain it is "letelt" -> "letetl" -> "lettel".
Other palindromes such as "tleelt" can also be obtained in 2 moves.
It can be shown that it is not possible to obtain a palindrome in less than 2 moves.
```

**Constraints:**

- `1 <= s.length <= 2000`
- `s` consists only of lowercase English letters.
- `s` can be converted to a palindrome using a finite number of moves.

## Hints

- Consider a greedy strategy.
- Let’s start by making the leftmost and rightmost characters match with some number of swaps.
- If we figure out how to do that using the minimum number of swaps, then we can delete the leftmost and rightmost characters and solve the problem recursively.

## Similar Questions

- [让字符串成为回文串的最少插入次数](https://leetcode.cn/problems/minimum-insertion-steps-to-make-a-string-palindrome/) (Hard)
- [最少翻转次数使二进制矩阵回文 I](https://leetcode.cn/problems/minimum-number-of-flips-to-make-binary-grid-palindromic-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minMovesToMakePalindrome(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minMovesToMakePalindrome(string s) {
        
    }
};
```
