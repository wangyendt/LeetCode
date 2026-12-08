---
id: "3663"
slug: "find-the-least-frequent-digit"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","math","counting"]
ac_rate: 71.9047619047619
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-least-frequent-digit/"
leetcode_com_url: "https://leetcode.com/problems/find-the-least-frequent-digit/"
---

# 3663. 出现频率最低的数字 / Find The Least Frequent Digit

## 中文题目

给你一个整数 `n`，找出在其十进制表示中出现频率 **最低** 的数字。如果多个数字的出现频率相同，则选择 **最小** 的那个数字。

以整数形式返回所选的数字。

数字 `x` 的出现频率是指它在 `n` 的十进制表示中的出现次数。

**示例 1:**

**输入：** n = 1553322

**输出：** 1

**解释：**

在 `n` 中，出现频率最低的数字是 1，它只出现了一次。所有其他数字都出现了两次。

**示例 2:**

**输入：** n = 723344511

**输出：** 2

**解释：**

在 `n` 中，出现频率最低的数字是 7、2 和 5，它们都只出现了一次。

**提示:**

- `1 <= n <= 231 - 1`

## English Statement

Given an integer `n`, find the digit that occurs **least** frequently in its decimal representation. If multiple digits have the same frequency, choose the **smallest** digit.

Return the chosen digit as an integer.

The **frequency** of a digit `x` is the number of times it appears in the decimal representation of `n`.

**Example 1:**

**Input:** n = 1553322

**Output:** 1

**Explanation:**

The least frequent digit in `n` is 1, which appears only once. All other digits appear twice.

**Example 2:**

**Input:** n = 723344511

**Output:** 2

**Explanation:**

The least frequent digits in `n` are 7, 2, and 5; each appears only once.

**Constraints:**

- `1 <= n <= 231​​​​​​​ - 1`

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int getLeastFrequentDigit(int n) {
        
    }
};
```
