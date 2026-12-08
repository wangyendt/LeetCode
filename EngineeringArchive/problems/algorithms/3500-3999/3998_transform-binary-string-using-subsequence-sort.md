---
id: "3998"
slug: "transform-binary-string-using-subsequence-sort"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 46.92643600940544
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/transform-binary-string-using-subsequence-sort/"
leetcode_com_url: "https://leetcode.com/problems/transform-binary-string-using-subsequence-sort/"
---

# 3998. 使用子序列排序转换二进制字符串 / Transform Binary String Using Subsequence Sort

## 中文题目

给你一个二进制字符串 `s`。

另给定一个字符串数组 `strs`，其中每个 `strs[i]` 的长度都与 `s` **相同**，并且仅由字符 `'0'`、`'1'` 和 `'?'` 组成。每个 `'?'` 都可以替换为 `'0'` 或 `'1'`。

你可以执行以下操作任意次（也可以不执行）：

- 选择 `s` 的任意一个 **子序列** `sub`。
- 将 `sub` 按 **非递减** 顺序排序。
- 用排序后的 `sub` 替换 `s` 中被选中的 **子序列**，其余字符保持不变。

返回一个布尔数组 `ans`。如果可以将 `strs[i]` 中的所有 `'?'` 替换为 `'0'` 或 `'1'`，并使用上述操作将 `s` 转换为替换后的字符串，则 `ans[i]` 为 `true`；否则为 `false`。

**子序列** 是指通过删除一个序列中的某些元素或不删除任何元素，并且不改变剩余元素相对顺序后得到的序列。

**示例 1：**

**输入：** s = "101", strs = \["1?1","0?1","0?0"\]

**输出：** \[true,true,false\]

**解释：**

| `i` | `strs[i]` | 替换方式 | 替换后的 `strs[i]` | 操作 | 结果 |
| --- | --- | --- | --- | --- | --- |
| 0 | `"1?1"` | `? → 0` | `"101"` | 与 `s` 相同。 | `true` |
| 1 | `"0?1"` | `? → 1` | `"011"` | 选择 `s` 中下标为 `[0..2]` 的子序列，得到 `"101"`。<br> 将 `"101"` 排序后得到 `"011" = strs[i]`。 | `true` |
| 2 | `"0?0"` | `? → 0` 或 `1` | `"000"` 或 `"010"` | 无法实现。 | `false` |

因此，`ans = [true, true, false]`。

**示例 2：**

**输入：** s = "1100", strs = \["0011","11?1","1?1?"\]

**输出：** \[true,false,true\]

**解释：**

| `i` | `strs[i]` | 替换方式 | 替换后的 `strs[i]` | 操作 | 结果 |
| --- | --- | --- | --- | --- | --- |
| 0 | `"0011"` | - | `"0011"` | 选择 `s` 中下标为 `[0..3]` 的子序列，得到 `"1100"`。<br> 将 `"1100"` 排序后得到 `"0011" = strs[i]`。 | `true` |
| 1 | `"11?1"` | `? → 0` | `"1101"` | 无法实现。 | `false` |
| 2 | `"1?1?"` | 第一个 `? → 0`<br> 第二个 `? → 0` | `"1010"` | 选择 `s` 中下标为 `[1, 2]` 的子序列，得到 `"10"`。<br> 将 `"10"` 排序后得到 `"01"`，因此 `s = "1010"`。 | `true` |

因此，`ans = [true, false, true]`。

**示例 3：**

**输入：** s = "1010", strs = \["0011"\]

**输出：** \[true\]

**解释：**

| `i` | `strs[i]` | 替换方式 | 替换后的 `strs[i]` | 操作 | 结果 |
| --- | --- | --- | --- | --- | --- |
| 0 | `"0011"` | - | `"0011"` | 选择 `s` 中下标为 `[0, 2, 3]` 的子序列，得到 `"110"`。<br> 将 `"110"` 排序后得到 `"011"`，因此 `s = "0011" = strs[i]`。 | `true` |

因此，`ans = [true]`。

**提示：**

- `1 <= n == s.length <= 2000`
- `s[i]` 为 `'0'` 或 `'1'`。
- `1 <= strs.length <= 2000`
- `strs[i].length == n`
- `strs[i]` 仅由 `'0'`、`'1'` 和 `'?'` 组成。

## English Statement

You are given a binary string `s`.

You are also given an array of strings `strs`, where each `strs[i]` has the **same** length as `s` and consists of characters `'0'`, `'1'`, and `'?'`. Each `'?'` can be replaced by either `'0'` or `'1'`.

You may perform the following operation any number of times (including zero):

- Choose any subsequence `sub` of `s`.
- Sort `sub` in **non-decreasing** order.
- Replace the chosen **subsequence** in `s` with the sorted `sub`, keeping all other characters unchanged.

Return a boolean array `ans`, where `ans[i]` is `true` if it's possible to replace all `'?'` in `strs[i]` with `'0'` or `'1'` and transform `s` into the resulting string using the allowed operation above, otherwise return `false`.

**Example 1:**

**Input:** s = "101", strs = \["1?1","0?1","0?0"\]

**Output:** \[true,true,false\]

**Explanation:**

| `i` | `strs[i]` | Replacement | Result `strs[i]` | Operation(s) | Result |
| --- | --- | --- | --- | --- | --- |
| 0 | `"1?1"` | `? → 0` | `"101"` | Matches `s`. | `true` |
| 1 | `"0?1"` | `? → 1` | `"011"` | Select the subsequence at indices `[0..2]` of `s` → `"101"`.<br> Sort `"101"` to get `"011" = strs[i]`. | `true` |
| 2 | `"0?0"` | `? → 0` or `1` | `"000"` or `"010"` | Not feasible. | `false` |

Thus, `ans = [true, true, false]`.

**Example 2:**

**Input:** s = "1100", strs = \["0011","11?1","1?1?"\]

**Output:** \[true,false,true\]

**Explanation:**

| `i` | `strs[i]` | Replacement | Result `strs[i]` | Operation(s) | Result |
| --- | --- | --- | --- | --- | --- |
| 0 | `"0011"` | - | `"0011"` | Select the subsequence at indices `[0..3]` of `s` → `"1100"`.<br> Sort `"1100"` to get `"0011" = strs[i]`. | `true` |
| 1 | `"11?1"` | `? → 0` | `"1101"` | Not feasible. | `false` |
| 2 | `"1?1?"` | First `? → 0`<br> Second `? → 0` | `"1010"` | Select the subsequence at indices `[1, 2]` of `s` → `"10"`.<br> Sort `"10"` to get `"01"`, so `s = "1010"`. | `true` |

Thus, `ans = [true, false, true]`.

**Example 3:**

**Input:** s = "1010", strs = \["0011"\]

**Output:** \[true\]

**Explanation:**

| `i` | `strs[i]` | Replacement | Result `strs[i]` | Operation(s) | Result |
| --- | --- | --- | --- | --- | --- |
| 0 | `"0011"` | - | `"0011"` | Select the subsequence at indices `[0, 2, 3]` of `s` → `"110"`.<br> Sort `"110"` to get `"011"`, so `s = "0011" = strs[i]`. | `true` |

Thus, `ans = [true]`.

**Constraints:**

- `1 <= n == s.length <= 2000`
- `s[i]` is either `'0'` or `'1'`.
- `1 <= strs.length <= 2000`
- `strs[i].length == n`
- `strs[i]` is either `'0'`, `'1'`, or `'?'`​​​​​​​.

## Hints

- Sorting a binary subsequence can only move `'0'` characters to the left and `'1'` characters to the right.
- Therefore, a binary string `t` is reachable from `s` if both strings contain the same number of `'1'` characters and, for every prefix, `t` contains no more `'1'` characters than the corresponding prefix of `s`.
- For each string in `strs`, determine how many `'?'` characters must become `'1'`. To minimize the number of ones in every prefix, assign these ones to the rightmost possible `'?'` positions.
- After this assignment, check the prefix condition against `s`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def transformStr(self, s: str, strs: List[str]) -> List[bool]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<bool> transformStr(string s, vector<string>& strs) {
        
    }
};
```
