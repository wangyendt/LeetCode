---
id: "1542"
slug: "find-longest-awesome-substring"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","hash-table","string"]
ac_rate: 53.78408538155598
likes: 158
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-longest-awesome-substring/"
leetcode_com_url: "https://leetcode.com/problems/find-longest-awesome-substring/"
---

# 1542. 找出最长的超赞子字符串 / Find Longest Awesome Substring

## 中文题目

给你一个字符串 `s` 。请返回 `s` 中最长的 **超赞子字符串** 的长度。

「超赞子字符串」需满足满足下述两个条件：

- 该字符串是 `s` 的一个非空子字符串
- 进行任意次数的字符交换后，该字符串可以变成一个回文字符串

**示例 1：**

```
输入：s = "3242415"
输出：5
解释："24241" 是最长的超赞子字符串，交换其中的字符后，可以得到回文 "24142"
```

**示例 2：**

```
输入：s = "12345678"
输出：1
```

**示例 3：**

```
输入：s = "213123"
输出：6
解释："213123" 是最长的超赞子字符串，交换其中的字符后，可以得到回文 "231132"
```

**示例 4：**

```
输入：s = "00"
输出：2
```

**提示：**

- `1 <= s.length <= 10^5`
- `s` 仅由数字组成

## English Statement

You are given a string `s`. An **awesome** substring is a non-empty substring of `s` such that we can make any number of swaps in order to make it a palindrome.

Return *the length of the maximum length **awesome substring** of* `s`.

**Example 1:**

```
Input: s = "3242415"
Output: 5
Explanation: "24241" is the longest awesome substring, we can form the palindrome "24142" with some swaps.
```

**Example 2:**

```
Input: s = "12345678"
Output: 1
```

**Example 3:**

```
Input: s = "213123"
Output: 6
Explanation: "213123" is the longest awesome substring, we can form the palindrome "231132" with some swaps.
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists only of digits.

## Hints

- Given the character counts, under what conditions can a palindrome be formed ?
- From left to right, use bitwise xor-operation to compute for any prefix the number of times modulo 2 of each digit. (mask ^= (1<<(s\[i\]-'0')).
- Expected complexity is O(n\*A) where A is the alphabet (10).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestAwesome(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestAwesome(string s) {
        
    }
};
```
