---
id: "395"
slug: "longest-substring-with-at-least-k-repeating-characters"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","divide-and-conquer","sliding-window"]
ac_rate: 53.27051905902564
likes: 1025
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-substring-with-at-least-k-repeating-characters/"
leetcode_com_url: "https://leetcode.com/problems/longest-substring-with-at-least-k-repeating-characters/"
---

# 395. 至少有 K 个重复字符的最长子串 / Longest Substring with At Least K Repeating Characters

## 中文题目

给你一个字符串 `s` 和一个整数 `k` ，请你找出 `s` 中的最长子串， 要求该子串中的每一字符出现次数都不少于 `k` 。返回这一子串的长度。

如果不存在这样的子字符串，则返回 0。

**示例 1：**

```
输入：s = "aaabb", k = 3
输出：3
解释：最长子串为 "aaa" ，其中 'a' 重复了 3 次。
```

**示例 2：**

```
输入：s = "ababbc", k = 2
输出：5
解释：最长子串为 "ababb" ，其中 'a' 重复了 2 次， 'b' 重复了 3 次。
```

**提示：**

- `1 <= s.length <= 104`
- `s` 仅由小写英文字母组成
- `1 <= k <= 105`

## English Statement

Given a string `s` and an integer `k`, return *the length of the longest substring of* `s` *such that the frequency of each character in this substring is greater than or equal to* `k`.

if no such substring exists, return 0.

**Example 1:**

```
Input: s = "aaabb", k = 3
Output: 3
Explanation: The longest substring is "aaa", as 'a' is repeated 3 times.
```

**Example 2:**

```
Input: s = "ababbc", k = 2
Output: 5
Explanation: The longest substring is "ababb", as 'a' is repeated 2 times and 'b' is repeated 3 times.
```

**Constraints:**

- `1 <= s.length <= 104`
- `s` consists of only lowercase English letters.
- `1 <= k <= 105`

## Hints

_No hints available._

## Similar Questions

- [重复 K 次的最长子序列](https://leetcode.cn/problems/longest-subsequence-repeated-k-times/) (Hard)
- [等计数子串的数量](https://leetcode.cn/problems/number-of-equal-count-substrings/) (Medium)
- [子字符串的最优划分](https://leetcode.cn/problems/optimal-partition-of-string/) (Medium)
- [最多 K 个重复元素的最长子数组](https://leetcode.cn/problems/length-of-longest-subarray-with-at-most-k-frequency/) (Medium)
- [找出出现至少三次的最长特殊子字符串 II](https://leetcode.cn/problems/find-longest-special-substring-that-occurs-thrice-ii/) (Medium)
- [找出出现至少三次的最长特殊子字符串 I](https://leetcode.cn/problems/find-longest-special-substring-that-occurs-thrice-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestSubstring(string s, int k) {
        
    }
};
```
