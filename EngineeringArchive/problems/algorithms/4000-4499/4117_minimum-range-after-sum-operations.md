---
id: "4117"
slug: "minimum-range-after-sum-operations"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 84.08437200383509
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-range-after-sum-operations/"
leetcode_com_url: "https://leetcode.com/problems/minimum-range-after-sum-operations/"
---

# 4117. 求和操作以后的最小极差 / Minimum Range After Sum Operations

## 中文题目

给你三个整数 `a`、`b` 和 `c`。

你可以执行以下操作 **任意** 次（包括零次）：

- 选择三个整数中的一个，并将其 **替换** 为另外两个整数之和。另外两个整数保持不变。

三个整数的 **极差** 定义为 **最大值** 与 **最小值** 之差。

返回执行任意次操作后可以得到的 **最小极差**。

**示例 1：**

**输入：** a = 9, b = 2, c = 5

**输出：** 5

**解释：**

一种得到最小极差的操作序列如下：

- 将 `a` 设为 `b + c = 2 + 5 = 7`。此时三个整数为 `a = 7`，`b = 2`，`c = 5`。
- 三个整数的极差为 `max(7, 2, 5) - min(7, 2, 5) = 7 - 2 = 5`。

**示例 2：**

**输入：** a = 5, b = 7, c = 6

**输出：** 2

**解释：**

不执行任何操作，三个整数的极差为 `max(5, 7, 6) - min(5, 7, 6) = 7 - 5 = 2`。

**示例 3：**

**输入：** a = 3, b = 3, c = 3

**输出：** 0

**解释：**

不执行任何操作，三个整数的极差为 `max(3, 3, 3) - min(3, 3, 3) = 3 - 3 = 0`。

**提示：**

- `1 <= a, b, c <= 100`

## English Statement

You are given three integers `a`, `b`, and `c`.

You may perform the following operation **any** number of times (including zero):

- Choose one of the three integers and **replace** it with the sum of the other two integers. The other two integers remain unchanged.

The **range** of three integers is defined as the difference between the **maximum value** and the **minimum value**.

Return the **minimum range** that can be obtained after performing the operation any number of times.

**Example 1:**

**Input:** a = 9, b = 2, c = 5

**Output:** 5

**Explanation:**

One sequence of operations which results in the minimum range is as follows:

- Set `a` to `b + c = 2 + 5 = 7`. The three integers are now `a = 7`, `b = 2`, `c = 5`.
- The range of the three integers is `max(7, 2, 5) - min(7, 2, 5) = 7 - 2 = 5`.

**Example 2:**

**Input:** a = 5, b = 7, c = 6

**Output:** 2

**Explanation:**

Without doing any operations, the range of the three integers is `max(5, 7, 6) - min(5, 7, 6) = 7 - 5 = 2`.

**Example 3:**

**Input:** a = 3, b = 3, c = 3

**Output:** 0

**Explanation:**

Without doing any operations, the range of the three integers is `max(3, 3, 3) - min(3, 3, 3) = 3 - 3 = 0`.

**Constraints:**

- `1 <= a, b, c <= 100`

## Hints

- Sort the three values as x <= y <= z. What range can you obtain by replacing z with x + y?
- Because all values are positive, the middle value of the sorted triple can never decrease after an operation.
- After any operation, the range equals the larger of the two unchanged values, which is at least the original middle value. Compare this lower bound, achieved by replacing z, with the original range.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minRange(self, a: int, b: int, c: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minRange(int a, int b, int c) {
        
    }
};
```
