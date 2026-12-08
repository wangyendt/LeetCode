---
id: "2287"
slug: "rearrange-characters-to-make-target-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string","counting"]
ac_rate: 65.58466176815728
likes: 75
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/rearrange-characters-to-make-target-string/"
leetcode_com_url: "https://leetcode.com/problems/rearrange-characters-to-make-target-string/"
---

# 2287. 重排字符形成目标字符串 / Rearrange Characters to Make Target String

## 中文题目

给你两个下标从 **0** 开始的字符串 `s` 和 `target` 。你可以从 `s` 取出一些字符并将其重排，得到若干新的字符串。

从 `s` 中取出字符并重新排列，返回可以形成 `target` 的 **最大** 副本数。

**示例 1：**

```
输入：s = "ilovecodingonleetcode", target = "code"
输出：2
解释：
对于 "code" 的第 1 个副本，选取下标为 4 、5 、6 和 7 的字符。
对于 "code" 的第 2 个副本，选取下标为 17 、18 、19 和 20 的字符。
形成的字符串分别是 "ecod" 和 "code" ，都可以重排为 "code" 。
可以形成最多 2 个 "code" 的副本，所以返回 2 。
```

**示例 2：**

```
输入：s = "abcba", target = "abc"
输出：1
解释：
选取下标为 0 、1 和 2 的字符，可以形成 "abc" 的 1 个副本。 
可以形成最多 1 个 "abc" 的副本，所以返回 1 。
注意，尽管下标 3 和 4 分别有额外的 'a' 和 'b' ，但不能重用下标 2 处的 'c' ，所以无法形成 "abc" 的第 2 个副本。
```

**示例 3：**

```
输入：s = "abbaccaddaeea", target = "aaaaa"
输出：1
解释：
选取下标为 0 、3 、6 、9 和 12 的字符，可以形成 "aaaaa" 的 1 个副本。
可以形成最多 1 个 "aaaaa" 的副本，所以返回 1 。
```

**提示：**

- `1 <= s.length <= 100`
- `1 <= target.length <= 10`
- `s` 和 `target` 由小写英文字母组成

**注意：**本题与 [1189. “气球” 的最大数量](https://leetcode.cn/problems/maximum-number-of-balloons/) 相同。

## English Statement

You are given two **0-indexed** strings `s` and `target`. You can take some letters from `s` and rearrange them to form new strings.

Return *the **maximum** number of copies of* `target` *that can be formed by taking letters from* `s` *and rearranging them.*

**Example 1:**

```
Input: s = "ilovecodingonleetcode", target = "code"
Output: 2
Explanation:
For the first copy of "code", take the letters at indices 4, 5, 6, and 7.
For the second copy of "code", take the letters at indices 17, 18, 19, and 20.
The strings that are formed are "ecod" and "code" which can both be rearranged into "code".
We can make at most two copies of "code", so we return 2.
```

**Example 2:**

```
Input: s = "abcba", target = "abc"
Output: 1
Explanation:
We can make one copy of "abc" by taking the letters at indices 0, 1, and 2.
We can make at most one copy of "abc", so we return 1.
Note that while there is an extra 'a' and 'b' at indices 3 and 4, we cannot reuse the letter 'c' at index 2, so we cannot make a second copy of "abc".
```

**Example 3:**

```
Input: s = "abbaccaddaeea", target = "aaaaa"
Output: 1
Explanation:
We can make one copy of "aaaaa" by taking the letters at indices 0, 3, 6, 9, and 12.
We can make at most one copy of "aaaaa", so we return 1.
```

**Constraints:**

- `1 <= s.length <= 100`
- `1 <= target.length <= 10`
- `s` and `target` consist of lowercase English letters.

**Note:** This question is the same as [1189: Maximum Number of Balloons.](https://leetcode.com/problems/maximum-number-of-balloons/description/)

## Hints

- Count the frequency of each character in s and target.
- Consider each letter one at a time. If there are x occurrences of a letter in s and y occurrences of the same letter in target, how many copies of this letter can we make?
- We can make floor(x / y) copies of the letter.

## Similar Questions

- [拼写单词](https://leetcode.cn/problems/find-words-that-can-be-formed-by-characters/) (Easy)
- [子串的最大出现次数](https://leetcode.cn/problems/maximum-number-of-occurrences-of-a-substring/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int rearrangeCharacters(string s, string target) {
        
    }
};
```
