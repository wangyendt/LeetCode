---
id: "3639"
slug: "minimum-time-to-activate-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search"]
ac_rate: 46.58374510138013
likes: 15
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-time-to-activate-string/"
leetcode_com_url: "https://leetcode.com/problems/minimum-time-to-activate-string/"
---

# 3639. 变为活跃状态的最小时间 / Minimum Time to Activate String

## 中文题目

给你一个长度为 `n` 的字符串 `s` 和一个整数数组 `order`，其中 `order` 是范围 `[0, n - 1]` 内数字的一个 **排列**。

从时间 `t = 0` 开始，在每个时间点，将字符串 `s` 中下标为 `order[t]` 的字符替换为 `'*'`。

如果 **子字符串** 包含 **至少** 一个 `'*'` ，则认为该子字符串有效。

如果字符串中 **有效子字符串** 的总数大于或等于 `k`，则称该字符串为 **活跃** 字符串。

返回字符串 `s` 变为 **活跃** 状态的最小时间 `t`。如果无法变为活跃状态，返回 -1。

**示例 1:**

**输入:** s = "abc", order = \[1,0,2\], k = 2

**输出:** 0

**解释:**

| `t` | `order[t]` | 修改后的 `s` | 有效子字符串 | 计数 | 激活状态<br> (计数 >= k) |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | `"a*c"` | `"*"`, `"a*"`, `"*c"`, `"a*c"` | 4 | 是 |

字符串 `s` 在 `t = 0` 时变为激活状态。因此，答案是 0。

**示例 2:**

**输入:** s = "cat", order = \[0,2,1\], k = 6

**输出:** 2

**解释:**

| `t` | `order[t]` | 修改后的 `s` | 有效子字符串 | 计数 | 激活状态<br> (计数 >= k) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | `"*at"` | `"*"`, `"*a"`, `"*at"` | 3 | 否 |
| 1 | 2 | `"*a*"` | `"*"`, `"*a"`, `"*a*"`, `"a*"`, `"*"` | 5 | 否 |
| 2 | 1 | `"***"` | 所有子字符串(包含 `'*'`) | 6 | 是 |

字符串 `s` 在 `t = 2` 时变为激活状态。因此，答案是 2。

**示例 3:**

**输入:** s = "xy", order = \[0,1\], k = 4

**输出:** -1

**解释:**

即使完成所有替换，也无法得到 `k = 4` 个有效子字符串。因此，答案是 -1。

**提示:**

- `1 <= n == s.length <= 105`
- `order.length == n`
- `0 <= order[i] <= n - 1`
- `s` 由小写英文字母组成。
- `order` 是从 0 到 `n - 1` 的整数排列。
- `1 <= k <= 109`

## English Statement

You are given a string `s` of length `n` and an integer array `order`, where `order` is a **permutation** of the numbers in the range `[0, n - 1]`.

Starting from time `t = 0`, replace the character at index `order[t]` in `s` with `'*'` at each time step.

A **substring** is **valid** if it contains **at least** one `'*'`.

A string is **active** if the total number of **valid** substrings is greater than or equal to `k`.

Return the **minimum** time `t` at which the string `s` becomes **active**. If it is impossible, return -1.

**Example 1:**

**Input:** s = "abc", order = \[1,0,2\], k = 2

**Output:** 0

**Explanation:**

| `t` | `order[t]` | Modified `s` | Valid Substrings | Count | Active<br> (Count >= k) |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | `"a*c"` | `"*"`, `"a*"`, `"*c"`, `"a*c"` | 4 | Yes |

The string `s` becomes active at `t = 0`. Thus, the answer is 0.

**Example 2:**

**Input:** s = "cat", order = \[0,2,1\], k = 6

**Output:** 2

**Explanation:**

| `t` | `order[t]` | Modified `s` | Valid Substrings | Count | Active<br> (Count >= k) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | `"*at"` | `"*"`, `"*a"`, `"*at"` | 3 | No |
| 1 | 2 | `"*a*"` | `"*"`, `"*a"`, `"*a*"`, `"a*"`, `"*"` | 5 | No |
| 2 | 1 | `"***"` | All substrings (contain `'*'`) | 6 | Yes |

The string `s` becomes active at `t = 2`. Thus, the answer is 2.

**Example 3:**

**Input:** s = "xy", order = \[0,1\], k = 4

**Output:** -1

**Explanation:**

Even after all replacements, it is impossible to obtain `k = 4` valid substrings. Thus, the answer is -1.

**Constraints:**

- `1 <= n == s.length <= 105`
- `order.length == n`
- `0 <= order[i] <= n - 1`
- `s` consists of lowercase English letters.
- `order` is a permutation of integers from 0 to `n - 1`.
- `1 <= k <= 109`

## Hints

- Binary-search on `t` and for each `t` mark the first `t+1` positions in `order` as `*`, then in one pass subtract from `n(n+1)/2` the substrings of each non-`*` run of length `L` (`L(L+1)/2`) and check if the remainder >= `k`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minTime(self, s: str, order: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minTime(string s, vector<int>& order, int k) {
        
    }
};
```
