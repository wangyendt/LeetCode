---
id: "3959"
slug: "check-good-integer"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","simulation"]
ac_rate: 82.79118572927597
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-good-integer/"
leetcode_com_url: "https://leetcode.com/problems/check-good-integer/"
---

# 3959. 判定好整数 / Check Good Integer

## 中文题目

给你一个正整数 `n`。

令 `digitSum` 表示 `n` 的各位数字之和，令 `squareSum` 表示 `n` 的各位数字平方之和。

如果一个整数满足 `squareSum - digitSum >= 50`，则称它是 **好整数** 。

如果 `n` 是好整数，返回 `true`；否则，返回 `false`。

**示例 1：**

**输入：** n = 1000

**输出：** false

**解释：**

- 1000 的数字为 1、0、0 和 0。
- `digitSum` 为 `1 + 0 + 0 + 0 = 1`。
- `squareSum` 为 `12 + 02 + 02 + 02 = 1`。
- `squareSum - digitSum` 为 `1 - 1 = 0`。由于 0 小于 50，因此输出 `false`。

**示例 2：**

**输入：** n = 19

**输出：** true

**解释：**

- 19 的数字为 1 和 9。
- `digitSum` 为 `1 + 9 = 10`。
- `squareSum` 为 `12 + 92 = 1 + 81 = 82`。
- `squareSum - digitSum` 为 `82 - 10 = 72`。由于 72 大于等于 50，因此输出 `true`。

**提示：**

- `1 <= n <= 109`

## English Statement

You are given a positive integer `n`.

Let `digitSum` be the sum of the digits of `n`, and let `squareSum` be the sum of the squares of the digits of `n`.

An integer is called **good** if `squareSum - digitSum >= 50`.

Return `true` if `n` is good. Otherwise, return `false`.

**Example 1:**

**Input:** n = 1000

**Output:** false

**Explanation:**

- The digits of 1000 are 1, 0, 0, and 0.
- The `digitSum` is `1 + 0 + 0 + 0 = 1`.
- The `squareSum` is `12 + 02 + 02 + 02 = 1`.
- The `squareSum - digitSum` is `1 - 1 = 0`. As 0 is not greater than or equal to 50, the output is `false`.

**Example 2:**

**Input:** n = 19

**Output:** true

**Explanation:**

- The digits of 19 are 1 and 9.
- The `digitSum` is `1 + 9 = 10`.
- The `squareSum` is `12 + 92 = 1 + 81 = 82`.
- The `squareSum - digitSum` is `82 - 10 = 72`. As 72 is greater than or equal to 50, the output is `true`.

**Constraints:**

- `1 <= n <= 109`

## Hints

- Pure simulation problem.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkGoodInteger(int n) {
        
    }
};
```
