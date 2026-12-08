---
id: "2207"
slug: "maximize-number-of-subsequences-in-a-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string","prefix-sum"]
ac_rate: 41.17943330791038
likes: 65
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximize-number-of-subsequences-in-a-string/"
leetcode_com_url: "https://leetcode.com/problems/maximize-number-of-subsequences-in-a-string/"
---

# 2207. 字符串中最多数目的子序列 / Maximize Number of Subsequences in a String

## 中文题目

给你一个下标从 **0** 开始的字符串 `text` 和另一个下标从 **0** 开始且长度为 `2` 的字符串 `pattern` ，两者都只包含小写英文字母。

你可以在 `text` 中任意位置插入 **一个** 字符，这个插入的字符必须是 `pattern[0]` **或者** `pattern[1]` 。注意，这个字符可以插入在 `text` 开头或者结尾的位置。

请你返回插入一个字符后，`text` 中最多包含多少个等于 `pattern` 的 **子序列** 。

**子序列** 指的是将一个字符串删除若干个字符后（也可以不删除），剩余字符保持原本顺序得到的字符串。

**示例 1：**

```
输入：text = "abdcdbc", pattern = "ac"
输出：4
解释：
如果我们在 text[1] 和 text[2] 之间添加 pattern[0] = 'a' ，那么我们得到 "abadcdbc" 。那么 "ac" 作为子序列出现 4 次。
其他得到 4 个 "ac" 子序列的方案还有 "aabdcdbc" 和 "abdacdbc" 。
但是，"abdcadbc" ，"abdccdbc" 和 "abdcdbcc" 这些字符串虽然是可行的插入方案，但是只出现了 3 次 "ac" 子序列，所以不是最优解。
可以证明插入一个字符后，无法得到超过 4 个 "ac" 子序列。
```

**示例 2：**

```
输入：text = "aabb", pattern = "ab"
输出：6
解释：
可以得到 6 个 "ab" 子序列的部分方案为 "aaabb" ，"aaabb" 和 "aabbb" 。
```

**提示：**

- `1 <= text.length <= 105`
- `pattern.length == 2`
- `text` 和 `pattern` 都只包含小写英文字母。

## English Statement

You are given a **0-indexed** string `text` and another **0-indexed** string `pattern` of length `2`, both of which consist of only lowercase English letters.

You can add **either** `pattern[0]` **or** `pattern[1]` anywhere in `text` **exactly once**. Note that the character can be added even at the beginning or at the end of `text`.

Return *the **maximum** number of times* `pattern` *can occur as a **subsequence** of the modified* `text`.

A **subsequence** is a string that can be derived from another string by deleting some or no characters without changing the order of the remaining characters.

**Example 1:**

```
Input: text = "abdcdbc", pattern = "ac"
Output: 4
Explanation:
If we add pattern[0] = 'a' in between text[1] and text[2], we get "abadcdbc". Now, the number of times "ac" occurs as a subsequence is 4.
Some other strings which have 4 subsequences "ac" after adding a character to text are "aabdcdbc" and "abdacdbc".
However, strings such as "abdcadbc", "abdccdbc", and "abdcdbcc", although obtainable, have only 3 subsequences "ac" and are thus suboptimal.
It can be shown that it is not possible to get more than 4 subsequences "ac" by adding only one character.
```

**Example 2:**

```
Input: text = "aabb", pattern = "ab"
Output: 6
Explanation:
Some of the strings which can be obtained from text and have 6 subsequences "ab" are "aaabb", "aaabb", and "aabbb".
```

**Constraints:**

- `1 <= text.length <= 105`
- `pattern.length == 2`
- `text` and `pattern` consist only of lowercase English letters.

## Hints

- Find the optimal position to add pattern\[0\] so that the number of subsequences is maximized. Similarly, find the optimal position to add pattern\[1\].
- For each of the above cases, count the number of times the pattern occurs as a subsequence in text. The larger count is the required answer.

## Similar Questions

- [最长公共子序列](https://leetcode.cn/problems/longest-common-subsequence/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumSubsequenceCount(self, text: str, pattern: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumSubsequenceCount(string text, string pattern) {
        
    }
};
```
