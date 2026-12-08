---
id: "3692"
slug: "majority-frequency-characters"
difficulty: "Easy"
category: "Algorithms"
tags: []
ac_rate: 69.04148783977111
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/majority-frequency-characters/"
leetcode_com_url: "https://leetcode.com/problems/majority-frequency-characters/"
---

# 3692. 众数频率字符 / Majority Frequency Characters

## 中文题目

给你一个由小写英文字母组成的字符串 `s`。

对于一个值 `k`，**频率组** 是在 `s` 中恰好出现 `k` 次的字符集合。

**众数频率组** 是包含 **不同** 字符数量最多的频率组。

返回一个字符串，包含众数频率组中的所有字符，字符的顺序 **不限** 。如果两个或多个频率组的大小并列最大，则选择其频率 `k` **较大** 的那个组。

**示例 1:**

**输入:** s = "aaabbbccdddde"

**输出:** "ab"

**解释:**

| 频率 (k) | 组中不同字符 | 组大小 | 是否众数? |
| --- | --- | --- | --- |
| 4 | {d} | 1 | 否 |
| 3 | {a, b} | 2 | **是** |
| 2 | {c} | 1 | 否 |
| 1 | {e} | 1 | 否 |

字符 `'a'` 和 `'b'` 的频率相同，都为 3，它们在众数频率组中。

**示例 2:**

**输入:** s = "abcd"

**输出:** "abcd"

**解释:**

| 频率 (k) | 组中不同字符 | 组大小 | 是否众数? |
| --- | --- | --- | --- |
| 1 | {a, b, c, d} | 4 | **是** |

所有字符的频率都相同，都为 1，它们都在众数频率组中。

**示例 3:**

**输入:** s = "pfpfgi"

**输出:** "fp"

**解释:**

| 频率 (k) | 组中不同字符 | 组大小 | 是否众数? |
| --- | --- | --- | --- |
| 2 | {p, f} | 2 | **是** |
| 1 | {g, i} | 2 | 否 (组大小并列，选择频率更大的 k = 2) |

字符 `'p'` 和 `'f'` 的频率相同，都为 2，它们在众数频率组中。频率为 1 的组大小并列，但我们选择频率更高的组 2。

**提示:**

- `1 <= s.length <= 100`
- `s` 只包含小写英文字母。

## English Statement

You are given a string `s` consisting of lowercase English letters.

The **frequency group** for a value `k` is the set of characters that appear exactly `k` times in s.

The **majority frequency group** is the frequency group that contains the largest number of **distinct** characters.

Return a string containing all characters in the majority frequency group, in **any** order. If two or more frequency groups tie for that largest size, pick the group whose frequency `k` is **larger**.

**Example 1:**

**Input:** s = "aaabbbccdddde"

**Output:** "ab"

**Explanation:**

| Frequency (k) | Distinct characters in group | Group size | Majority? |
| --- | --- | --- | --- |
| 4 | {d} | 1 | No |
| 3 | {a, b} | 2 | **Yes** |
| 2 | {c} | 1 | No |
| 1 | {e} | 1 | No |

Both characters `'a'` and `'b'` share the same frequency 3, they are in the majority frequency group. `"ba"` is also a valid answer.

**Example 2:**

**Input:** s = "abcd"

**Output:** "abcd"

**Explanation:**

| Frequency (k) | Distinct characters in group | Group size | Majority? |
| --- | --- | --- | --- |
| 1 | {a, b, c, d} | 4 | **Yes** |

All characters share the same frequency 1, they are all in the majority frequency group.

**Example 3:**

**Input:** s = "pfpfgi"

**Output:** "fp"

**Explanation:**

| Frequency (k) | Distinct characters in group | Group size | Majority? |
| --- | --- | --- | --- |
| 2 | {p, f} | 2 | **Yes** |
| 1 | {g, i} | 2 | No (tied size, lower frequency) |

Both characters `'p'` and `'f'` share the same frequency 2, they are in the majority frequency group. There is a tie in group size with frequency 1, but we pick the higher frequency: 2.

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists only of lowercase English letters.

## Hints

- Start by counting the frequency of each character in the string.
- Group characters based on their frequencies.
- Identify the group with the largest number of distinct characters.
- If multiple groups tie, select the one with the higher frequency value.
- Construct the answer string using all characters from that chosen group.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def majorityFrequencyGroup(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string majorityFrequencyGroup(string s) {
        
    }
};
```
