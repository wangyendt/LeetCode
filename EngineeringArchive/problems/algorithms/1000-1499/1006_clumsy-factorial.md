---
id: "1006"
slug: "clumsy-factorial"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","math","simulation"]
ac_rate: 64.18905646375799
likes: 206
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/clumsy-factorial/"
leetcode_com_url: "https://leetcode.com/problems/clumsy-factorial/"
---

# 1006. 笨阶乘 / Clumsy Factorial

## 中文题目

通常，正整数 `n` 的阶乘是所有小于或等于 `n` 的正整数的乘积。例如，`factorial(10) = 10 * 9 * 8 * 7 * 6 * 5 * 4 * 3 * 2 * 1`。

相反，我们设计了一个笨阶乘 `clumsy`：在整数的递减序列中，我们以一个固定顺序的操作符序列来依次替换原有的乘法操作符：乘法(\*)，除法(/)，加法(+)和减法(-)。

例如，`clumsy(10) = 10 * 9 / 8 + 7 - 6 * 5 / 4 + 3 - 2 * 1`。然而，这些运算仍然使用通常的算术运算顺序：我们在任何加、减步骤之前执行所有的乘法和除法步骤，并且按从左到右处理乘法和除法步骤。

另外，我们使用的除法是地板除法（*floor division*），所以 `10 * 9 / 8` 等于 `11`。这保证结果是一个整数。

实现上面定义的笨函数：给定一个整数 `N`，它返回 `N` 的笨阶乘。

**示例 1：**

```
输入：4
输出：7
解释：7 = 4 * 3 / 2 + 1
```

**示例 2：**

```
输入：10
输出：12
解释：12 = 10 * 9 / 8 + 7 - 6 * 5 / 4 + 3 - 2 * 1
```

**提示：**

1. `1 <= N <= 10000`
2. `-2^31 <= answer <= 2^31 - 1` （答案保证符合 32 位整数。）

## English Statement

The **factorial** of a positive integer `n` is the product of all positive integers less than or equal to `n`.

- For example, `factorial(10) = 10 * 9 * 8 * 7 * 6 * 5 * 4 * 3 * 2 * 1`.

We make a **clumsy factorial** using the integers in decreasing order by swapping out the multiply operations for a fixed rotation of operations with multiply `'*'`, divide `'/'`, add `'+'`, and subtract `'-'` in this order.

- For example, `clumsy(10) = 10 * 9 / 8 + 7 - 6 * 5 / 4 + 3 - 2 * 1`.

However, these operations are still applied using the usual order of operations of arithmetic. We do all multiplication and division steps before any addition or subtraction steps, and multiplication and division steps are processed left to right.

Additionally, the division that we use is floor division such that `10 * 9 / 8 = 90 / 8 = 11`.

Given an integer `n`, return *the clumsy factorial of* `n`.

**Example 1:**

```
Input: n = 4
Output: 7
Explanation: 7 = 4 * 3 / 2 + 1
```

**Example 2:**

```
Input: n = 10
Output: 12
Explanation: 12 = 10 * 9 / 8 + 7 - 6 * 5 / 4 + 3 - 2 * 1
```

**Constraints:**

- `1 <= n <= 104`

## Hints

_No hints available._

## Similar Questions

- [统计计算机解锁顺序排列数](https://leetcode.cn/problems/count-the-number-of-computer-unlocking-permutations/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def clumsy(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int clumsy(int n) {
        
    }
};
```
