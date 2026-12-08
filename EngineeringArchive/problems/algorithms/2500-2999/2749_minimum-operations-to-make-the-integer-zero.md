---
id: "2749"
slug: "minimum-operations-to-make-the-integer-zero"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","brainteaser","enumeration"]
ac_rate: 48.740003017956845
likes: 69
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-the-integer-zero/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-the-integer-zero/"
---

# 2749. 得到整数零需要执行的最少操作数 / Minimum Operations to Make the Integer Zero

## 中文题目

给你两个整数：`num1` 和 `num2` 。

在一步操作中，你需要从范围 `[0, 60]` 中选出一个整数 `i` ，并从 `num1` 减去 `2i + num2` 。

请你计算，要想使 `num1` 等于 `0` 需要执行的最少操作数，并以整数形式返回。

如果无法使 `num1` 等于 `0` ，返回 `-1` 。

**示例 1：**

```
输入：num1 = 3, num2 = -2
输出：3
解释：可以执行下述步骤使 3 等于 0 ：
- 选择 i = 2 ，并从 3 减去 22 + (-2) ，num1 = 3 - (4 + (-2)) = 1 。
- 选择 i = 2 ，并从 1 减去 22 + (-2) ，num1 = 1 - (4 + (-2)) = -1 。
- 选择 i = 0 ，并从 -1 减去 20 + (-2) ，num1 = (-1) - (1 + (-2)) = 0 。
可以证明 3 是需要执行的最少操作数。
```

**示例 2：**

```
输入：num1 = 5, num2 = 7
输出：-1
解释：可以证明，执行操作无法使 5 等于 0 。
```

**提示：**

- `1 <= num1 <= 109`
- `-109 <= num2 <= 109`

## English Statement

You are given two integers `num1` and `num2`.

In one operation, you can choose integer `i` in the range `[0, 60]` and subtract `2i + num2` from `num1`.

Return *the integer denoting the **minimum** number of operations needed to make* `num1` *equal to* `0`.

If it is impossible to make `num1` equal to `0`, return `-1`.

**Example 1:**

```
Input: num1 = 3, num2 = -2
Output: 3
Explanation: We can make 3 equal to 0 with the following operations:
- We choose i = 2 and subtract 22 + (-2) from 3, 3 - (4 + (-2)) = 1.
- We choose i = 2 and subtract 22 + (-2) from 1, 1 - (4 + (-2)) = -1.
- We choose i = 0 and subtract 20 + (-2) from -1, (-1) - (1 + (-2)) = 0.
It can be proven, that 3 is the minimum number of operations that we need to perform.
```

**Example 2:**

```
Input: num1 = 5, num2 = 7
Output: -1
Explanation: It can be proven, that it is impossible to make 5 equal to 0 with the given operation.
```

**Constraints:**

- `1 <= num1 <= 109`
- `-109 <= num2 <= 109`

## Hints

- If we want to make integer n equal to 0 by only subtracting powers of 2 from n, in how many operations can we achieve it?
- We need at least - the number of bits in the binary representation of n, and at most - n.
- Notice that, if it is possible to make num1 equal to 0, then we need at most 60 operations.
- Iterate on the number of operations.

## Similar Questions

- [坏了的计算器](https://leetcode.cn/problems/broken-calculator/) (Medium)
- [将 x 减到 0 的最小操作数](https://leetcode.cn/problems/minimum-operations-to-reduce-x-to-zero/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def makeTheIntegerZero(self, num1: int, num2: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int makeTheIntegerZero(int num1, int num2) {
        
    }
};
```
