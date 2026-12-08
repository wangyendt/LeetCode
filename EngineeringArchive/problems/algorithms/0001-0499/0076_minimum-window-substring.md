---
id: "76"
slug: "minimum-window-substring"
difficulty: "Hard"
category: "Algorithms"
tags: ["hash-table","string","sliding-window"]
ac_rate: 49.79493928739655
likes: 3738
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-window-substring/"
leetcode_com_url: "https://leetcode.com/problems/minimum-window-substring/"
---

# 76. 最小覆盖子串 / Minimum Window Substring

## 中文题目

给定两个字符串 `s` 和 `t`，长度分别是 `m` 和 `n`，返回 s 中的 **最短窗口 子串**，使得该子串包含 `t` 中的每一个字符（**包括重复字符**）。如果没有这样的子串，返回空字符串 `""`。

测试用例保证答案唯一。

**示例 1：**

```
输入：s = "ADOBECODEBANC", t = "ABC"
输出："BANC"
解释：最小覆盖子串 "BANC" 包含来自字符串 t 的 'A'、'B' 和 'C'。
```

**示例 2：**

```
输入：s = "a", t = "a"
输出："a"
解释：整个字符串 s 是最小覆盖子串。
```

**示例 3:**

```
输入: s = "a", t = "aa"
输出: ""
解释: t 中两个字符 'a' 均应包含在 s 的子串中，
因此没有符合条件的子字符串，返回空字符串。
```

**提示：**

- `m == s.length`
- `n == t.length`
- `1 <= m, n <= 105`
- `s` 和 `t` 由英文字母组成

**进阶：**你能设计一个在 `O(m + n)` 时间内解决此问题的算法吗？

## English Statement

Given two strings `s` and `t` of lengths `m` and `n` respectively, return *the **minimum window*** ***substring*** *of* `s` *such that every character in* `t` *(**including duplicates**) is included in the window*. If there is no such substring, return *the empty string* `""`.

The testcases will be generated such that the answer is **unique**.

**Example 1:**

```
Input: s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.
```

**Example 2:**

```
Input: s = "a", t = "a"
Output: "a"
Explanation: The entire string s is the minimum window.
```

**Example 3:**

```
Input: s = "a", t = "aa"
Output: ""
Explanation: Both 'a's from t must be included in the window.
Since the largest window of s only has one 'a', return empty string.
```

**Constraints:**

- `m == s.length`
- `n == t.length`
- `1 <= m, n <= 105`
- `s` and `t` consist of uppercase and lowercase English letters.

**Follow up:** Could you find an algorithm that runs in `O(m + n)` time?

## Hints

- Use two pointers to create a window of letters in s, which would have all the characters from t.
- Expand the right pointer until all the characters of t are covered.
- Once all the characters are covered, move the left pointer and ensure that all the characters are still covered to minimize the subarray size.
- Continue expanding the right and left pointers until you reach the end of s.

## Similar Questions

- [串联所有单词的子串](https://leetcode.cn/problems/substring-with-concatenation-of-all-words/) (Hard)
- [长度最小的子数组](https://leetcode.cn/problems/minimum-size-subarray-sum/) (Medium)
- [滑动窗口最大值](https://leetcode.cn/problems/sliding-window-maximum/) (Hard)
- [字符串的排列](https://leetcode.cn/problems/permutation-in-string/) (Medium)
- [最小区间](https://leetcode.cn/problems/smallest-range-covering-elements-from-k-lists/) (Hard)
- [最小窗口子序列](https://leetcode.cn/problems/minimum-window-subsequence/) (Hard)
- [统计重新排列后包含另一个字符串的子字符串数目 II](https://leetcode.cn/problems/count-substrings-that-can-be-rearranged-to-contain-a-string-ii/) (Hard)
- [统计重新排列后包含另一个字符串的子字符串数目 I](https://leetcode.cn/problems/count-substrings-that-can-be-rearranged-to-contain-a-string-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string minWindow(string s, string t) {
        
    }
};
```
