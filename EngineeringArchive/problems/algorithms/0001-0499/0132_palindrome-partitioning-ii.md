---
id: "132"
slug: "palindrome-partitioning-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 51.26359756576202
likes: 870
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/palindrome-partitioning-ii/"
leetcode_com_url: "https://leetcode.com/problems/palindrome-partitioning-ii/"
---

# 132. 分割回文串 II / Palindrome Partitioning II

## 中文题目

给你一个字符串 `s`，请你将 `s` 分割成一些子串，使每个子串都是回文串。

返回符合要求的 **最少分割次数** 。

**示例 1：**

```
输入：s = "aab"
输出：1
解释：只需一次分割就可将 s 分割成 ["aa","b"] 这样两个回文子串。
```

**示例 2：**

```
输入：s = "a"
输出：0
```

**示例 3：**

```
输入：s = "ab"
输出：1
```

**提示：**

- `1 <= s.length <= 2000`
- `s` 仅由小写英文字母组成

## English Statement

Given a string `s`, partition `s` such that every substring of the partition is a palindrome.

Return *the **minimum** cuts needed for a palindrome partitioning of* `s`.

**Example 1:**

```
Input: s = "aab"
Output: 1
Explanation: The palindrome partitioning ["aa","b"] could be produced using 1 cut.
```

**Example 2:**

```
Input: s = "a"
Output: 0
```

**Example 3:**

```
Input: s = "ab"
Output: 1
```

**Constraints:**

- `1 <= s.length <= 2000`
- `s` consists of lowercase English letters only.

## Hints

_No hints available._

## Similar Questions

- [分割回文串](https://leetcode.cn/problems/palindrome-partitioning/) (Medium)
- [分割回文串 IV](https://leetcode.cn/problems/palindrome-partitioning-iv/) (Hard)
- [不重叠回文子字符串的最大数目](https://leetcode.cn/problems/maximum-number-of-non-overlapping-palindrome-substrings/) (Hard)
- [好分区的数目](https://leetcode.cn/problems/number-of-great-partitions/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minCut(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minCut(string s) {
        
    }
};
```
