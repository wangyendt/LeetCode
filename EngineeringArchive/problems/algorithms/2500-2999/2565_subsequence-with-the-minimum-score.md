---
id: "2565"
slug: "subsequence-with-the-minimum-score"
difficulty: "Hard"
category: "Algorithms"
tags: ["two-pointers","string","binary-search"]
ac_rate: 39.42091929062613
likes: 52
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/subsequence-with-the-minimum-score/"
leetcode_com_url: "https://leetcode.com/problems/subsequence-with-the-minimum-score/"
---

# 2565. 最少得分子序列 / Subsequence With the Minimum Score

## 中文题目

给你两个字符串 `s` 和 `t` 。

你可以从字符串 `t` 中删除任意数目的字符。

如果没有从字符串 `t` 中删除字符，那么得分为 `0` ，否则：

- 令 `left` 为删除字符中的最小下标。
- 令 `right` 为删除字符中的最大下标。

字符串的得分为 `right - left + 1` 。

请你返回使 `t` 成为 `s` 子序列的最小得分。

一个字符串的 **子序列** 是从原字符串中删除一些字符后（也可以一个也不删除），剩余字符不改变顺序得到的字符串。（比方说 `"ace"` 是 `"abcde"` 的子序列，但是 `"aec"` 不是）。

**示例 1：**

```
输入：s = "abacaba", t = "bzaa"
输出：1
解释：这个例子中，我们删除下标 1 处的字符 "z" （下标从 0 开始）。
字符串 t 变为 "baa" ，它是字符串 "abacaba" 的子序列，得分为 1 - 1 + 1 = 1 。
1 是能得到的最小得分。
```

**示例 2：**

```
输入：s = "cde", t = "xyz"
输出：3
解释：这个例子中，我们将下标为 0， 1 和 2 处的字符 "x" ，"y" 和 "z" 删除（下标从 0 开始）。
字符串变成 "" ，它是字符串 "cde" 的子序列，得分为 2 - 0 + 1 = 3 。
3 是能得到的最小得分。
```

**提示：**

- `1 <= s.length, t.length <= 105`
- `s` 和 `t` 都只包含小写英文字母。

## English Statement

You are given two strings `s` and `t`.

You are allowed to remove any number of characters from the string `t`.

The score of the string is `0` if no characters are removed from the string `t`, otherwise:

- Let `left` be the minimum index among all removed characters.
- Let `right` be the maximum index among all removed characters.

Then the score of the string is `right - left + 1`.

Return *the minimum possible score to make* `t` *a subsequence of* `s`*.*

A **subsequence** of a string is a new string that is formed from the original string by deleting some (can be none) of the characters without disturbing the relative positions of the remaining characters. (i.e., `"ace"` is a subsequence of `"abcde"` while `"aec"` is not).

**Example 1:**

```
Input: s = "abacaba", t = "bzaa"
Output: 1
Explanation: In this example, we remove the character "z" at index 1 (0-indexed).
The string t becomes "baa" which is a subsequence of the string "abacaba" and the score is 1 - 1 + 1 = 1.
It can be proven that 1 is the minimum score that we can achieve.
```

**Example 2:**

```
Input: s = "cde", t = "xyz"
Output: 3
Explanation: In this example, we remove characters "x", "y" and "z" at indices 0, 1, and 2 (0-indexed).
The string t becomes "" which is a subsequence of the string "cde" and the score is 2 - 0 + 1 = 3.
It can be proven that 3 is the minimum score that we can achieve.
```

**Constraints:**

- `1 <= s.length, t.length <= 105`
- `s` and `t` consist of only lowercase English letters.

## Hints

- Maintain two pointers: i and j. We need to perform a similar operation: while t\[0:i\] + t\[j:n\] is not a subsequence of the string s, increase j.
- We can check the condition greedily. Create the array leftmost\[i\] which denotes minimum index k, such that in prefix s\[0:k\] exists subsequence t\[0:i\]. Similarly, we define rightmost\[i\].
- If leftmost\[i\] < rightmost\[j\] then t\[0:i\] + t\[j:n\] is the subsequence of s.

## Similar Questions

- [最长公共子序列](https://leetcode.cn/problems/longest-common-subsequence/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumScore(self, s: str, t: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumScore(string s, string t) {
        
    }
};
```
