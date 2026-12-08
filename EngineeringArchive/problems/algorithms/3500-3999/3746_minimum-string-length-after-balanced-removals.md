---
id: "3746"
slug: "minimum-string-length-after-balanced-removals"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","string","counting"]
ac_rate: 82.2755253661643
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-string-length-after-balanced-removals/"
leetcode_com_url: "https://leetcode.com/problems/minimum-string-length-after-balanced-removals/"
---

# 3746. 等量移除后的字符串最小长度 / Minimum String Length After Balanced Removals

## 中文题目

给你一个仅由字符 `'a'` 和 `'b'` 组成的字符串 `s`。

你可以反复移除 **任意子字符串** ，只要该子字符串中 `'a'` 和 `'b'` 的数量相等。每次移除后，剩余部分的字符串将无缝拼接在一起。

返回一个整数，表示经过任意次数的操作后，字符串可能的 **最小长度** 。

**子字符串** 是字符串中一个连续、非空的字符序列。

**示例 1：**

**输入：** s = `"aabbab"`

**输出：** 0

**解释：**

子字符串 `"aabbab"` 中有三个 `'a'` 和三个 `'b'`。由于它们的数量相等，可以直接移除整个字符串，最小长度为 0。

**示例 2：**

**输入：** s = `"aaaa"`

**输出：** 4

**解释：**

字符串 `"aaaa"` 中每个子字符串都仅包含 `'a'`，无法移除任何部分，因此最小长度仍为 4。

**示例 3：**

**输入：** s = `"aaabb"`

**输出：** 1

**解释：**

首先移除子字符串 `"ab"`，剩下 `"aab"`。然后再移除新的子字符串 `"ab"`，剩下 `"a"`。无法再移除任何部分，因此最小长度为 1。

**提示：**

- `1 <= s.length <= 105`
- `s[i]` 是 `'a'` 或 `'b'`。

## English Statement

You are given a string `s` consisting only of the characters `'a'` and `'b'`.

You are allowed to repeatedly remove **any substring** where the number of `'a'` characters is equal to the number of `'b'` characters. After each removal, the remaining parts of the string are concatenated together without gaps.

Return an integer denoting the **minimum possible length** of the string after performing any number of such operations.

**Example 1:**

**Input:** s = `"aabbab"`

**Output:** 0

**Explanation:**

The substring `"aabbab"` has three `'a'` and three `'b'`. Since their counts are equal, we can remove the entire string directly. The minimum length is 0.

**Example 2:**

**Input:** s = `"aaaa"`

**Output:** 4

**Explanation:**

Every substring of `"aaaa"` contains only `'a'` characters. No substring can be removed as a result, so the minimum length remains 4.

**Example 3:**

**Input:** s = `"aaabb"`

**Output:** 1

**Explanation:**

First, remove the substring `"ab"`, leaving `"aab"`. Next, remove the new substring `"ab"`, leaving `"a"`. No further removals are possible, so the minimum length is 1.

**Constraints:**

- `1 <= s.length <= 105`
- `s[i]` is either `'a'` or `'b'`.

## Hints

- Remove the longest possible balanced substring initially
- Let the count of a's be `count_a` and the count of b's be `count_b`. Can we derive the final length from these?
- The answer is `abs(count_a - count_b)`

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minLengthAfterRemovals(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minLengthAfterRemovals(string s) {
        
    }
};
```
