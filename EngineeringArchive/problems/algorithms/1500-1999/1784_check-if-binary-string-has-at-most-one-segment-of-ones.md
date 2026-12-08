---
id: "1784"
slug: "check-if-binary-string-has-at-most-one-segment-of-ones"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 62.032603491054715
likes: 93
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-binary-string-has-at-most-one-segment-of-ones/"
leetcode_com_url: "https://leetcode.com/problems/check-if-binary-string-has-at-most-one-segment-of-ones/"
---

# 1784. 检查二进制字符串字段 / Check if Binary String Has at Most One Segment of Ones

## 中文题目

给你一个二进制字符串 `s` ，该字符串 **不含前导零** 。

如果 `s` 包含 **零个或一个由连续的 `'1'` 组成的字段** ，返回 `true`​​​ 。否则，返回 `false` 。

**示例 1：**

```
输入：s = "1001"
输出：false
解释：由连续若干个 '1' 组成的字段数量为 2，返回 false
```

**示例 2：**

```
输入：s = "110"
输出：true
```

**提示：**

- `1 <= s.length <= 100`
- `s[i]`​​​​ 为 `'0'` 或 `'1'`
- `s[0]` 为 `'1'`

## English Statement

Given a binary string `s` **​​​​​without leading zeros**, return `true`​​​ *if* `s` *contains **at most one contiguous segment of ones***. Otherwise, return `false`.

**Example 1:**

```
Input: s = "1001"
Output: false
Explanation: The string has two segments of size 1.
```

**Example 2:**

```
Input: s = "110"
Output: true
```

**Constraints:**

- `1 <= s.length <= 100`
- `s[i]`​​​​ is either `'0'` or `'1'`.
- `s[0]` is `'1'`.

## Hints

- It's guaranteed to have at least one segment
- The string size is small so you can count all segments of ones with no that have no adjacent ones.

## Similar Questions

- [哪种连续子字符串更长](https://leetcode.cn/problems/longer-contiguous-segments-of-ones-than-zeros/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def checkOnesSegment(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkOnesSegment(string s) {
        
    }
};
```
