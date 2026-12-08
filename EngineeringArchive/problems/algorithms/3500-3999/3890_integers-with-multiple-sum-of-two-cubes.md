---
id: "3890"
slug: "integers-with-multiple-sum-of-two-cubes"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","counting","enumeration","sorting"]
ac_rate: 48.159831756046266
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/integers-with-multiple-sum-of-two-cubes/"
leetcode_com_url: "https://leetcode.com/problems/integers-with-multiple-sum-of-two-cubes/"
---

# 3890. 可由多种立方和构造的整数 / Integers With Multiple Sum of Two Cubes

## 中文题目

给你一个整数 `n`。

当存在 **至少** 两组不同的整数对 `(a, b)` 满足以下条件时，整数 `x` 被称为 **好整数**：

- `a` 和 `b` 是正整数。
- `a <= b`
- `x = a3 + b3`

返回一个数组，其中包含所有小于等于 `n` 的好整数，并按升序排序。

**示例 1：**

**输入：** n = 4104

**输出：** \[1729,4104\]

**解释：**

在小于等于 4104 的整数中，好整数包括：

- 1729：`13 + 123 = 1729`，以及 `93 + 103 = 1729`。
- 4104：`23 + 163 = 4104`，以及 `93 + 153 = 4104`。

因此，答案是 `[1729, 4104]`。

**示例 2：**

**输入：** n = 578

**输出：** \[\]

**解释：**

不存在小于等于 578 的好整数，因此答案是空数组。

**提示：**

- `1 <= n <= 109`

## English Statement

You are given an integer `n`.

An integer `x` is considered **good** if there exist **at least** two **distinct** pairs `(a, b)` such that:

- `a` and `b` are positive integers.
- `a <= b`
- `x = a3 + b3`

Return an array containing all good integers **less than or equal to** `n`, sorted in ascending order.

**Example 1:**

**Input:** n = 4104

**Output:** \[1729,4104\]

**Explanation:**

Among integers less than or equal to 4104, the good integers are:

- 1729: `13 + 123 = 1729` and `93 + 103 = 1729`.
- 4104: `23 + 163 = 4104` and `93 + 153 = 4104`.

Thus, the answer is `[1729, 4104]`.

**Example 2:**

**Input:** n = 578

**Output:** \[\]

**Explanation:**

There are no good integers less than or equal to 578, so the answer is an empty array.

**Constraints:**

- `1 <= n <= 109`

## Hints

- Iterate over all pairs `(a, b)` with `a <= b` and `a3 + b3 <= n`
- Use a map to count how many times each value of `a3 + b3` appears
- A value is good if it can be formed by at least two distinct pairs
- Collect all such values and return them in sorted order

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findGoodIntegers(self, n: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findGoodIntegers(int n) {
        
    }
};
```
