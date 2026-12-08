---
id: "2696"
slug: "minimum-string-length-after-removing-substrings"
difficulty: "Easy"
category: "Algorithms"
tags: ["stack","string","simulation"]
ac_rate: 76.97143757771045
likes: 68
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-string-length-after-removing-substrings/"
leetcode_com_url: "https://leetcode.com/problems/minimum-string-length-after-removing-substrings/"
---

# 2696. 删除子串后的字符串最小长度 / Minimum String Length After Removing Substrings

## 中文题目

给你一个仅由 **大写** 英文字符组成的字符串 `s` 。

你可以对此字符串执行一些操作，在每一步操作中，你可以从 `s` 中删除 **任一个** `"AB"` 或 `"CD"` 子字符串。

通过执行操作，删除所有 `"AB"` 和 `"CD"` 子串，返回可获得的最终字符串的 **最小** 可能长度。

**注意**，删除子串后，重新连接出的字符串可能会产生新的 `"AB"` 或 `"CD"` 子串。

**示例 1：**

```
输入：s = "ABFCACDB"
输出：2
解释：你可以执行下述操作：
- 从 "ABFCACDB" 中删除子串 "AB"，得到 s = "FCACDB" 。
- 从 "FCACDB" 中删除子串 "CD"，得到 s = "FCAB" 。
- 从 "FCAB" 中删除子串 "AB"，得到 s = "FC" 。
最终字符串的长度为 2 。
可以证明 2 是可获得的最小长度。
```

**示例 2：**

```
输入：s = "ACBBD"
输出：5
解释：无法执行操作，字符串长度不变。
```

**提示：**

- `1 <= s.length <= 100`
- `s` 仅由大写英文字母组成

## English Statement

You are given a string `s` consisting only of **uppercase** English letters.

You can apply some operations to this string where, in one operation, you can remove **any** occurrence of one of the substrings `"AB"` or `"CD"` from `s`.

Return *the **minimum** possible length of the resulting string that you can obtain*.

**Note** that the string concatenates after removing the substring and could produce new `"AB"` or `"CD"` substrings.

**Example 1:**

```
Input: s = "ABFCACDB"
Output: 2
Explanation: We can do the following operations:
- Remove the substring "ABFCACDB", so s = "FCACDB".
- Remove the substring "FCACDB", so s = "FCAB".
- Remove the substring "FCAB", so s = "FC".
So the resulting length of the string is 2.
It can be shown that it is the minimum length that we can obtain.
```

**Example 2:**

```
Input: s = "ACBBD"
Output: 5
Explanation: We cannot do any operations on the string so the length remains the same.
```

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists only of uppercase English letters.

## Hints

- Can we use brute force to solve the problem?
- Repeatedly traverse the string to find and remove the substrings “AB” and “CD” until no more occurrences exist.
- Can the solution be optimized using a stack?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minLength(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minLength(string s) {
        
    }
};
```
