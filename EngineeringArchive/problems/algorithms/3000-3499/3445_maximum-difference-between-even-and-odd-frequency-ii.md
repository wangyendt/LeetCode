---
id: "3445"
slug: "maximum-difference-between-even-and-odd-frequency-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","enumeration","prefix-sum","sliding-window"]
ac_rate: 52.84904323175053
likes: 35
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-difference-between-even-and-odd-frequency-ii/"
leetcode_com_url: "https://leetcode.com/problems/maximum-difference-between-even-and-odd-frequency-ii/"
---

# 3445. 奇偶频次间的最大差值 II / Maximum Difference Between Even and Odd Frequency II

## 中文题目

给你一个字符串 `s` 和一个整数 `k` 。请你找出 `s` 的子字符串 `subs` 中两个字符的出现频次之间的 **最大** 差值，`freq[a] - freq[b]` ，其中：

- `subs` 的长度 **至少** 为 `k` 。
- 字符 `a` 在 `subs` 中出现奇数次。
- 字符 `b` 在 `subs` 中出现非 0 偶数次。

返回 **最大** 差值。

**注意** ，`subs` 可以包含超过 2 个 **互不相同** 的字符。

**子字符串** 是字符串中的一个连续字符序列。

**示例 1：**

**输入：**s = "12233", k = 4

**输出：**-1

**解释：**

对于子字符串 `"12233"` ，`'1'` 的出现次数是 1 ，`'3'` 的出现次数是 2 。差值是 `1 - 2 = -1` 。

**示例 2：**

**输入：**s = "1122211", k = 3

**输出：**1

**解释：**

对于子字符串 `"11222"` ，`'2'` 的出现次数是 3 ，`'1'` 的出现次数是 2 。差值是 `3 - 2 = 1` 。

**示例 3：**

**输入：**s = "110", k = 3

**输出：**-1

**提示：**

- `3 <= s.length <= 3 * 104`
- `s` 仅由数字 `'0'` 到 `'4'` 组成。
- 输入保证至少存在一个子字符串是由一个出现奇数次的字符和一个出现偶数次的字符组成。
- `1 <= k <= s.length`

## English Statement

You are given a string `s` and an integer `k`. Your task is to find the **maximum** difference between the frequency of **two** characters, `freq[a] - freq[b]`, in a substring `subs` of `s`, such that:

- `subs` has a size of **at least** `k`.
- Character `a` has an *odd frequency* in `subs`.
- Character `b` has a **non-zero** *even frequency* in `subs`.

Return the **maximum** difference.

**Note** that `subs` can contain more than 2 **distinct** characters.

**Example 1:**

**Input:** s = "12233", k = 4

**Output:** -1

**Explanation:**

For the substring `"12233"`, the frequency of `'1'` is 1 and the frequency of `'3'` is 2. The difference is `1 - 2 = -1`.

**Example 2:**

**Input:** s = "1122211", k = 3

**Output:** 1

**Explanation:**

For the substring `"11222"`, the frequency of `'2'` is 3 and the frequency of `'1'` is 2. The difference is `3 - 2 = 1`.

**Example 3:**

**Input:** s = "110", k = 3

**Output:** -1

**Constraints:**

- `3 <= s.length <= 3 * 104`
- `s` consists only of digits `'0'` to `'4'`.
- The input is generated that at least one substring has a character with an even frequency and a character with an odd frequency.
- `1 <= k <= s.length`

## Hints

- Fix the two characters.
- Use prefix sum (maintain 2 characters' parities as status).

## Similar Questions

- [最高频元素的频数](https://leetcode.cn/problems/frequency-of-the-most-frequent-element/) (Medium)
- [最大频率元素计数](https://leetcode.cn/problems/count-elements-with-maximum-frequency/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maxDifference(self, s: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxDifference(string s, int k) {
        
    }
};
```
