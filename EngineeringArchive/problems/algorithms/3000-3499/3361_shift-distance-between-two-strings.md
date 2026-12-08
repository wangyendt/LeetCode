---
id: "3361"
slug: "shift-distance-between-two-strings"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","string","prefix-sum"]
ac_rate: 59.27037982284942
likes: 23
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/shift-distance-between-two-strings/"
leetcode_com_url: "https://leetcode.com/problems/shift-distance-between-two-strings/"
---

# 3361. 两个字符串的切换距离 / Shift Distance Between Two Strings

## 中文题目

给你两个长度相同的字符串 `s` 和 `t` ，以及两个整数数组 `nextCost` 和 `previousCost` 。

一次操作中，你可以选择 `s` 中的一个下标 `i` ，执行以下操作 **之一** ：

- 将 `s[i]` 切换为字母表中的下一个字母，如果 `s[i] == 'z'` ，切换后得到 `'a'` 。操作的代价为 `nextCost[j]` ，其中 `j` 表示 `s[i]` 在字母表中的下标。
- 将 `s[i]` 切换为字母表中的上一个字母，如果 `s[i] == 'a'` ，切换后得到 `'z'` 。操作的代价为 `previousCost[j]` ，其中 `j` 是 `s[i]` 在字母表中的下标。

**切换距离** 指的是将字符串 `s` 变为字符串 `t` 的 **最少** 操作代价总和。

请你返回从 `s` 到 `t` 的 **切换距离** 。

**示例 1：**

**输入：**s = "abab", t = "baba", nextCost = \[100,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0\], previousCost = \[1,100,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0\]

**输出：**2

**解释：**

- 选择下标 `i = 0` 并将 `s[0]` 向前切换 25 次，总代价为 1 。
- 选择下标 `i = 1` 并将 `s[1]` 向后切换 25 次，总代价为 0 。
- 选择下标 `i = 2` 并将 `s[2]` 向前切换 25 次，总代价为 1 。
- 选择下标 `i = 3` 并将 `s[3]` 向后切换 25 次，总代价为 0 。

**示例 2：**

**输入：**s = "leet", t = "code", nextCost = \[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1\], previousCost = \[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1\]

**输出：**31

**解释：**

- 选择下标 `i = 0` 并将 `s[0]` 向前切换 9 次，总代价为 9 。
- 选择下标 `i = 1` 并将 `s[1]` 向后切换 10 次，总代价为 10 。
- 选择下标 `i = 2` 并将 `s[2]` 向前切换 1 次，总代价为 1 。
- 选择下标 `i = 3` 并将 `s[3]` 向后切换 11 次，总代价为 11 。

**提示：**

- `1 <= s.length == t.length <= 105`
- `s` 和 `t` 都只包含小写英文字母。
- `nextCost.length == previousCost.length == 26`
- `0 <= nextCost[i], previousCost[i] <= 109`

## English Statement

You are given two strings `s` and `t` of the same length, and two integer arrays `nextCost` and `previousCost`.

In one operation, you can pick any index `i` of `s`, and perform **either one** of the following actions:

- Shift `s[i]` to the next letter in the alphabet. If `s[i] == 'z'`, you should replace it with `'a'`. This operation costs `nextCost[j]` where `j` is the index of `s[i]` in the alphabet.
- Shift `s[i]` to the previous letter in the alphabet. If `s[i] == 'a'`, you should replace it with `'z'`. This operation costs `previousCost[j]` where `j` is the index of `s[i]` in the alphabet.

The **shift distance** is the **minimum** total cost of operations required to transform `s` into `t`.

Return the **shift distance** from `s` to `t`.

**Example 1:**

**Input:** s = "abab", t = "baba", nextCost = \[100,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0\], previousCost = \[1,100,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0\]

**Output:** 2

**Explanation:**

- We choose index `i = 0` and shift `s[0]` 25 times to the previous character for a total cost of 1.
- We choose index `i = 1` and shift `s[1]` 25 times to the next character for a total cost of 0.
- We choose index `i = 2` and shift `s[2]` 25 times to the previous character for a total cost of 1.
- We choose index `i = 3` and shift `s[3]` 25 times to the next character for a total cost of 0.

**Example 2:**

**Input:** s = "leet", t = "code", nextCost = \[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1\], previousCost = \[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1\]

**Output:** 31

**Explanation:**

- We choose index `i = 0` and shift `s[0]` 9 times to the previous character for a total cost of 9.
- We choose index `i = 1` and shift `s[1]` 10 times to the next character for a total cost of 10.
- We choose index `i = 2` and shift `s[2]` 1 time to the previous character for a total cost of 1.
- We choose index `i = 3` and shift `s[3]` 11 times to the next character for a total cost of 11.

**Constraints:**

- `1 <= s.length == t.length <= 105`
- `s` and `t` consist only of lowercase English letters.
- `nextCost.length == previousCost.length == 26`
- `0 <= nextCost[i], previousCost[i] <= 109`

## Hints

- - For every unordered pair of characters `(a, b)`, the cost of turning `a` into `b` is equal to the minimum between:

  - If `i < j`, `nextCost[i] + nextCost[i + 1] + … + nextCost[j - 1]`, and `nextCost[i] + nextCost[i + 1] + … + nextCost[25] + nextCost[0] + … + nextCost[j - 1]` otherwise.
  - If `i < j`, `prevCost[i] + prevCost[i - 1] + … + prevCost[0] + prevCost[25] + … + prevCost[j + 1]`, and `prevCost[i] + prevCost[i - 1] + … + prevCost[j + 1]` otherwise.

  Where `i` and `j` are the indices of `a` and `b` in the alphabet.
- The shift distance is the sum of costs of turning `s[i]` into `t[i]`.

## Similar Questions

- [字母移位](https://leetcode.cn/problems/shifting-letters/) (Medium)
- [字母移位 II](https://leetcode.cn/problems/shifting-letters-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def shiftDistance(self, s: str, t: str, nextCost: List[int], previousCost: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long shiftDistance(string s, string t, vector<int>& nextCost, vector<int>& previousCost) {
        
    }
};
```
