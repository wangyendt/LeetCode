---
id: "2904"
slug: "shortest-and-lexicographically-smallest-beautiful-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","sliding-window"]
ac_rate: 50.05789539766465
likes: 66
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/shortest-and-lexicographically-smallest-beautiful-string/"
leetcode_com_url: "https://leetcode.com/problems/shortest-and-lexicographically-smallest-beautiful-string/"
---

# 2904. 最短且字典序最小的美丽子字符串 / Shortest and Lexicographically Smallest Beautiful String

## 中文题目

给你一个二进制字符串 `s` 和一个正整数 `k` 。

如果 `s` 的某个子字符串中 `1` 的个数恰好等于 `k` ，则称这个子字符串是一个 **美丽子字符串** 。

令 `len` 等于 **最短** 美丽子字符串的长度。

返回长度等于 `len` 且字典序 **最小** 的美丽子字符串。如果 `s` 中不含美丽子字符串，则返回一个 **空** 字符串。

对于相同长度的两个字符串 `a` 和 `b` ，如果在 `a` 和 `b` 出现不同的第一个位置上，`a` 中该位置上的字符严格大于 `b` 中的对应字符，则认为字符串 `a` 字典序 **大于** 字符串 `b` 。

- 例如，`"abcd"` 的字典序大于 `"abcc"` ，因为两个字符串出现不同的第一个位置对应第四个字符，而 `d` 大于 `c` 。

**示例 1：**

```
输入：s = "100011001", k = 3
输出："11001"
解释：示例中共有 7 个美丽子字符串：
1. 子字符串 "100011001" 。
2. 子字符串 "100011001" 。
3. 子字符串 "100011001" 。
4. 子字符串 "100011001" 。
5. 子字符串 "100011001" 。
6. 子字符串 "100011001" 。
7. 子字符串 "100011001" 。
最短美丽子字符串的长度是 5 。
长度为 5 且字典序最小的美丽子字符串是子字符串 "11001" 。
```

**示例 2：**

```
输入：s = "1011", k = 2
输出："11"
解释：示例中共有 3 个美丽子字符串：
1. 子字符串 "1011" 。
2. 子字符串 "1011" 。
3. 子字符串 "1011" 。
最短美丽子字符串的长度是 2 。
长度为 2 且字典序最小的美丽子字符串是子字符串 "11" 。 
```

**示例 3：**

```
输入：s = "000", k = 1
输出：""
解释：示例中不存在美丽子字符串。
```

**提示：**

- `1 <= s.length <= 100`
- `1 <= k <= s.length`

## English Statement

You are given a binary string `s` and a positive integer `k`.

A substring of `s` is **beautiful** if the number of `1`'s in it is exactly `k`.

Let `len` be the length of the **shortest** beautiful substring.

Return *the lexicographically **smallest** beautiful substring of string* `s` *with length equal to* `len`. If `s` doesn't contain a beautiful substring, return *an **empty** string*.

A string `a` is lexicographically **larger** than a string `b` (of the same length) if in the first position where `a` and `b` differ, `a` has a character strictly larger than the corresponding character in `b`.

- For example, `"abcd"` is lexicographically larger than `"abcc"` because the first position they differ is at the fourth character, and `d` is greater than `c`.

**Example 1:**

```
Input: s = "100011001", k = 3
Output: "11001"
Explanation: There are 7 beautiful substrings in this example:
1. The substring "100011001".
2. The substring "100011001".
3. The substring "100011001".
4. The substring "100011001".
5. The substring "100011001".
6. The substring "100011001".
7. The substring "100011001".
The length of the shortest beautiful substring is 5.
The lexicographically smallest beautiful substring with length 5 is the substring "11001".
```

**Example 2:**

```
Input: s = "1011", k = 2
Output: "11"
Explanation: There are 3 beautiful substrings in this example:
1. The substring "1011".
2. The substring "1011".
3. The substring "1011".
The length of the shortest beautiful substring is 2.
The lexicographically smallest beautiful substring with length 2 is the substring "11".
```

**Example 3:**

```
Input: s = "000", k = 1
Output: ""
Explanation: There are no beautiful substrings in this example.
```

**Constraints:**

- `1 <= s.length <= 100`
- `1 <= k <= s.length`

## Hints

- Notice that if we consider that index `i` is the leftmost index of a beautiful substring, it has only one candidate `j`, such that `s[i:j]` is beautiful and shortest too.
- We can iterate over all possibilities of leftmost index `i` take `s[i:j]` and compare with the shortest and the lexicographically smallest beautiful string we could get before index `i`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string shortestBeautifulSubstring(string s, int k) {
        
    }
};
```
