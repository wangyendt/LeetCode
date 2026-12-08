---
id: "3945"
slug: "digit-frequency-score"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","math"]
ac_rate: 88.57663283892792
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/digit-frequency-score/"
leetcode_com_url: "https://leetcode.com/problems/digit-frequency-score/"
---

# 3945. 计算数字频率得分 / Digit Frequency Score

## 中文题目

给你一个整数 `n`。

`n` 的 **得分** 定义为：对所有 **不同** 数字 `d`，计算 `d * freq(d)` 的总和，其中 `freq(d)` 表示数字 `d` 在 `n` 中出现的次数。

返回一个整数，表示 `n` 的得分。

**示例 1：**

**输入：** n = 122

**输出：** 5

**解释：**

- 数字 1 出现 1 次，贡献为 `1 * 1 = 1`。
- 数字 2 出现 2 次，贡献为 `2 * 2 = 4`。
- 因此，`n` 的得分为 `1 + 4 = 5`。

**示例 2：**

**输入：** n = 101

**输出：** 2

**解释：**

- 数字 0 出现 1 次，贡献为 `0 * 1 = 0`。
- 数字 1 出现 2 次，贡献为 `1 * 2 = 2`。
- 因此，`n` 的得分为 2。

**提示：**

- `1 <= n <= 109`

## English Statement

You are given an integer `n`.

The **score** of `n` is defined as the **sum** of `d * freq(d)` over all **distinct** digits `d`, where `freq(d)` denotes the number of times the digit `d` appears in `n`.

Return an integer denoting the score of `n`.

**Example 1:**

**Input:** n = 122

**Output:** 5

**Explanation:**

- The digit 1 appears 1 time, contributing `1 * 1 = 1`.
- The digit 2 appears 2 times, contributing `2 * 2 = 4`.
- Thus, the score of `n` is `1 + 4 = 5`.

**Example 2:**

**Input:** n = 101

**Output:** 2

**Explanation:**

- The digit 0 appears 1 time, contributing `0 * 1 = 0`.
- The digit 1 appears 2 times, contributing `1 * 2 = 2`.
- Thus, the score of `n` is 2.

**Constraints:**

- `1 <= n <= 109`

## Hints

- The answer is the sum of the digits.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int digitFrequencyScore(int n) {
        
    }
};
```
