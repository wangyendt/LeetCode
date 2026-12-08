---
id: "767"
slug: "reorganize-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","hash-table","string","counting","sorting","heap-priority-queue"]
ac_rate: 49.938414694789344
likes: 585
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/reorganize-string/"
leetcode_com_url: "https://leetcode.com/problems/reorganize-string/"
---

# 767. 重构字符串 / Reorganize String

## 中文题目

给定一个字符串 `s` ，检查是否能重新排布其中的字母，使得任意两个相邻字符不相同。

返回 *`s` 的任意可能的重新排列。若不可行，返回空字符串 `""`* 。

**示例 1:**

```
输入: s = "aab"
输出: "aba"
```

**示例 2:**

```
输入: s = "aaab"
输出: ""
```

**提示:**

- `1 <= s.length <= 500`
- `s` 只包含小写字母

## English Statement

Given a string `s`, rearrange the characters of `s` so that any two adjacent characters are not the same.

Return *any possible rearrangement of* `s` *or return* `""` *if not possible*.

**Example 1:**

```
Input: s = "aab"
Output: "aba"
```

**Example 2:**

```
Input: s = "aaab"
Output: ""
```

**Constraints:**

- `1 <= s.length <= 500`
- `s` consists of lowercase English letters.

## Hints

- Alternate placing the most common letters.

## Similar Questions

- [K 距离间隔重排字符串](https://leetcode.cn/problems/rearrange-string-k-distance-apart/) (Hard)
- [任务调度器](https://leetcode.cn/problems/task-scheduler/) (Medium)
- [最长快乐字符串](https://leetcode.cn/problems/longest-happy-string/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def reorganizeString(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string reorganizeString(string s) {
        
    }
};
```
