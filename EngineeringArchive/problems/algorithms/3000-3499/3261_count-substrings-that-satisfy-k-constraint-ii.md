---
id: "3261"
slug: "count-substrings-that-satisfy-k-constraint-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","string","binary-search","prefix-sum","sliding-window"]
ac_rate: 51.18387055783811
likes: 71
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-substrings-that-satisfy-k-constraint-ii/"
leetcode_com_url: "https://leetcode.com/problems/count-substrings-that-satisfy-k-constraint-ii/"
---

# 3261. 统计满足 K 约束的子字符串数量 II / Count Substrings That Satisfy K-Constraint II

## 中文题目

给你一个 **二进制** 字符串 `s` 和一个整数 `k`。

另给你一个二维整数数组 `queries` ，其中 `queries[i] = [li, ri]` 。

如果一个 **二进制字符串** 满足以下任一条件，则认为该字符串满足 **k 约束**：

- 字符串中 `0` 的数量最多为 `k`。
- 字符串中 `1` 的数量最多为 `k`。

返回一个整数数组 `answer` ，其中 `answer[i]` 表示 `s[li..ri]` 中满足 **k 约束** 的 子字符串 的数量。

**示例 1：**

**输入：**s = "0001111", k = 2, queries = \[\[0,6\]\]

**输出：**\[26\]

**解释：**

对于查询 `[0, 6]`， `s[0..6] = "0001111"` 的所有子字符串中，除 `s[0..5] = "000111"` 和 `s[0..6] = "0001111"` 外，其余子字符串都满足 k 约束。

**示例 2：**

**输入：**s = "010101", k = 1, queries = \[\[0,5\],\[1,4\],\[2,3\]\]

**输出：**\[15,9,3\]

**解释：**

`s` 的所有子字符串中，长度大于 3 的子字符串都不满足 k 约束。

**提示：**

- `1 <= s.length <= 105`
- `s[i]` 是 `'0'` 或 `'1'`
- `1 <= k <= s.length`
- `1 <= queries.length <= 105`
- `queries[i] == [li, ri]`
- `0 <= li <= ri < s.length`
- 所有查询互不相同

## English Statement

You are given a **binary** string `s` and an integer `k`.

You are also given a 2D integer array `queries`, where `queries[i] = [li, ri]`.

A **binary string** satisfies the **k-constraint** if **either** of the following conditions holds:

- The number of `0`'s in the string is at most `k`.
- The number of `1`'s in the string is at most `k`.

Return an integer array `answer`, where `answer[i]` is the number of substrings of `s[li..ri]` that satisfy the **k-constraint**.

**Example 1:**

**Input:** s = "0001111", k = 2, queries = \[\[0,6\]\]

**Output:** \[26\]

**Explanation:**

For the query `[0, 6]`, all substrings of `s[0..6] = "0001111"` satisfy the k-constraint except for the substrings `s[0..5] = "000111"` and `s[0..6] = "0001111"`.

**Example 2:**

**Input:** s = "010101", k = 1, queries = \[\[0,5\],\[1,4\],\[2,3\]\]

**Output:** \[15,9,3\]

**Explanation:**

The substrings of `s` with a length greater than 3 do not satisfy the k-constraint.

**Constraints:**

- `1 <= s.length <= 105`
- `s[i]` is either `'0'` or `'1'`.
- `1 <= k <= s.length`
- `1 <= queries.length <= 105`
- `queries[i] == [li, ri]`
- `0 <= li <= ri < s.length`
- All queries are distinct.

## Hints

- Answering online queries is tough. Try to answer them offline since the queries are known beforehand.
- For each index, how do you calculate the left boundary so that the given condition is satisfied?
- Using the precomputed left boundaries and a range data structure, you can now answer the queries optimally.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countKConstraintSubstrings(self, s: str, k: int, queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<long long> countKConstraintSubstrings(string s, int k, vector<vector<int>>& queries) {
        
    }
};
```
