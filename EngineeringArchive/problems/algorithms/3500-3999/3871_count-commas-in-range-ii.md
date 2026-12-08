---
id: "3871"
slug: "count-commas-in-range-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["math"]
ac_rate: 51.462430660615226
likes: 23
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-commas-in-range-ii/"
leetcode_com_url: "https://leetcode.com/problems/count-commas-in-range-ii/"
---

# 3871. 统计范围内的逗号 II / Count Commas in Range II

## 中文题目

给你一个整数 `n`。

返回将所有从 `[1, n]`（包含两端）范围内的整数以 **标准** 数字格式书写时所用到的 **逗号总数**。

在 **标准** 格式中：

- 从右边开始，每 **三位** 数字后插入一个逗号。
- 位数 **少于四位** 的数字不包含逗号。

**示例 1：**

**输入：** n = 1002

**输出：** 3

**解释：**

数字 `"1,000"`、`"1,001"` 和 `"1,002"` 每个都包含一个逗号，总计 3 个逗号。

**示例 2：**

**输入：** n = 998

**输出：** 0

**解释：**

从 1 到 998 的所有数字位数都少于四位，因此没有使用逗号。

**提示：**

- `1 <= n <= 1015`

## English Statement

You are given an integer `n`.

Return the **total** number of commas used when writing all integers from `[1, n]` (inclusive) in **standard** number formatting.

In **standard** formatting:

- A comma is inserted after **every three** digits from the right.
- Numbers with **fewer** than 4 digits contain no commas.

**Example 1:**

**Input:** n = 1002

**Output:** 3

**Explanation:**

The numbers `"1,000"`, `"1,001"`, and `"1,002"` each contain one comma, giving a total of 3.

**Example 2:**

**Input:** n = 998

**Output:** 0

**Explanation:**

**​​​​​​​**All numbers from 1 to 998 have fewer than four digits. Therefore, no commas are used.

**Constraints:**

- `1 <= n <= 1015`

## Hints

- Count the numbers in each comma group (1-3 digits, 4-6 digits, 7-9 digits, ...) and multiply by how many commas each number in that group has.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countCommas(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countCommas(long long n) {
        
    }
};
```
