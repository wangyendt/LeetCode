---
id: "2825"
slug: "make-string-a-subsequence-using-cyclic-increments"
difficulty: "Medium"
category: "Algorithms"
tags: ["two-pointers","string"]
ac_rate: 64.33216950777025
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/make-string-a-subsequence-using-cyclic-increments/"
leetcode_com_url: "https://leetcode.com/problems/make-string-a-subsequence-using-cyclic-increments/"
---

# 2825. 循环增长使字符串子序列等于另一个字符串 / Make String a Subsequence Using Cyclic Increments

## 中文题目

给你一个下标从 **0** 开始的字符串 `str1` 和 `str2` 。

一次操作中，你选择 `str1` 中的若干下标。对于选中的每一个下标 `i` ，你将 `str1[i]` **循环** 递增，变成下一个字符。也就是说 `'a'` 变成 `'b'` ，`'b'` 变成 `'c'` ，以此类推，`'z'` 变成 `'a'` 。

如果执行以上操作 **至多一次** ，可以让 `str2` 成为 `str1` 的子序列，请你返回 `true` ，否则返回 `false` 。

**注意：**一个字符串的子序列指的是从原字符串中删除一些（可以一个字符也不删）字符后，剩下字符按照原本先后顺序组成的新字符串。

**示例 1：**

```
输入：str1 = "abc", str2 = "ad"
输出：true
解释：选择 str1 中的下标 2 。
将 str1[2] 循环递增，得到 'd' 。
因此，str1 变成 "abd" 且 str2 现在是一个子序列。所以返回 true 。
```

**示例 2：**

```
输入：str1 = "zc", str2 = "ad"
输出：true
解释：选择 str1 中的下标 0 和 1 。
将 str1[0] 循环递增得到 'a' 。
将 str1[1] 循环递增得到 'd' 。
因此，str1 变成 "ad" 且 str2 现在是一个子序列。所以返回 true 。
```

**示例 3：**

```
输入：str1 = "ab", str2 = "d"
输出：false
解释：这个例子中，没法在执行一次操作的前提下，将 str2 变为 str1 的子序列。
所以返回 false 。
```

**提示：**

- `1 <= str1.length <= 105`
- `1 <= str2.length <= 105`
- `str1` 和 `str2` 只包含小写英文字母。

## English Statement

You are given two **0-indexed** strings `str1` and `str2`.

In an operation, you select a **set** of indices in `str1`, and for each index `i` in the set, increment `str1[i]` to the next character **cyclically**. That is `'a'` becomes `'b'`, `'b'` becomes `'c'`, and so on, and `'z'` becomes `'a'`.

Return `true` *if it is possible to make* `str2` *a subsequence of* `str1` *by performing the operation **at most once***, *and* `false` *otherwise*.

**Note:** A subsequence of a string is a new string that is formed from the original string by deleting some (possibly none) of the characters without disturbing the relative positions of the remaining characters.

**Example 1:**

```
Input: str1 = "abc", str2 = "ad"
Output: true
Explanation: Select index 2 in str1.
Increment str1[2] to become 'd'. 
Hence, str1 becomes "abd" and str2 is now a subsequence. Therefore, true is returned.
```

**Example 2:**

```
Input: str1 = "zc", str2 = "ad"
Output: true
Explanation: Select indices 0 and 1 in str1. 
Increment str1[0] to become 'a'. 
Increment str1[1] to become 'd'. 
Hence, str1 becomes "ad" and str2 is now a subsequence. Therefore, true is returned.
```

**Example 3:**

```
Input: str1 = "ab", str2 = "d"
Output: false
Explanation: In this example, it can be shown that it is impossible to make str2 a subsequence of str1 using the operation at most once. 
Therefore, false is returned.
```

**Constraints:**

- `1 <= str1.length <= 105`
- `1 <= str2.length <= 105`
- `str1` and `str2` consist of only lowercase English letters.

## Hints

- Consider the indices we will increment separately.
- We can maintain two pointers: pointer `i` for `str1` and pointer `j` for `str2`, while ensuring they remain within the bounds of the strings.
- If both `str1[i]` and `str2[j]` match, or if incrementing `str1[i]` matches `str2[j]`, we increase both pointers; otherwise, we increment only pointer `i`.
- It is possible to make `str2` a subsequence of `str1` if `j` is at the end of `str2`, after we can no longer find a match.

## Similar Questions

- [判断子序列](https://leetcode.cn/problems/is-subsequence/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def canMakeSubsequence(self, str1: str, str2: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canMakeSubsequence(string str1, string str2) {
        
    }
};
```
