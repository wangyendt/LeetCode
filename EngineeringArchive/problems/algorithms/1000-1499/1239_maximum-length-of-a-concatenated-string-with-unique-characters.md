---
id: "1239"
slug: "maximum-length-of-a-concatenated-string-with-unique-characters"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","string","backtracking"]
ac_rate: 50.083649450442564
likes: 260
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-length-of-a-concatenated-string-with-unique-characters/"
leetcode_com_url: "https://leetcode.com/problems/maximum-length-of-a-concatenated-string-with-unique-characters/"
---

# 1239. 串联字符串的最大长度 / Maximum Length of a Concatenated String with Unique Characters

## 中文题目

给定一个字符串数组 `arr`，字符串 `s` 是将 `arr` 的含有 **不同字母** 的 **子序列** 字符串 **连接** 所得的字符串。

请返回所有可行解 `s` 中最长长度。

**子序列** 是一种可以从另一个数组派生而来的数组，通过删除某些元素或不删除元素而不改变其余元素的顺序。

**示例 1：**

```
输入：arr = ["un","iq","ue"]
输出：4
解释：所有可能的串联组合是：
- ""
- "un"
- "iq"
- "ue"
- "uniq" ("un" + "iq")
- "ique" ("iq" + "ue")
最大长度为 4。
```

**示例 2：**

```
输入：arr = ["cha","r","act","ers"]
输出：6
解释：可能的解答有 "chaers" 和 "acters"。
```

**示例 3：**

```
输入：arr = ["abcdefghijklmnopqrstuvwxyz"]
输出：26
```

**提示：**

- `1 <= arr.length <= 16`
- `1 <= arr[i].length <= 26`
- `arr[i]` 中只含有小写英文字母

## English Statement

You are given an array of strings `arr`. A string `s` is formed by the **concatenation** of a **subsequence** of `arr` that has **unique characters**.

Return *the **maximum** possible length* of `s`.

A **subsequence** is an array that can be derived from another array by deleting some or no elements without changing the order of the remaining elements.

**Example 1:**

```
Input: arr = ["un","iq","ue"]
Output: 4
Explanation: All the valid concatenations are:
- ""
- "un"
- "iq"
- "ue"
- "uniq" ("un" + "iq")
- "ique" ("iq" + "ue")
Maximum length is 4.
```

**Example 2:**

```
Input: arr = ["cha","r","act","ers"]
Output: 6
Explanation: Possible longest valid concatenations are "chaers" ("cha" + "ers") and "acters" ("act" + "ers").
```

**Example 3:**

```
Input: arr = ["abcdefghijklmnopqrstuvwxyz"]
Output: 26
Explanation: The only string in arr has all 26 characters.
```

**Constraints:**

- `1 <= arr.length <= 16`
- `1 <= arr[i].length <= 26`
- `arr[i]` contains only lowercase English letters.

## Hints

- You can try all combinations and keep mask of characters you have.
- You can use DP.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxLength(self, arr: List[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxLength(vector<string>& arr) {
        
    }
};
```
