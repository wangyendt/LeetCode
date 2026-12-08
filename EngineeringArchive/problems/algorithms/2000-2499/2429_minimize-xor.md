---
id: "2429"
slug: "minimize-xor"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","bit-manipulation"]
ac_rate: 49.88818166179254
likes: 42
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimize-xor/"
leetcode_com_url: "https://leetcode.com/problems/minimize-xor/"
---

# 2429. 最小异或 / Minimize XOR

## 中文题目

给你两个正整数 `num1` 和 `num2` ，找出满足下述条件的正整数 `x` ：

- `x` 的置位数和 `num2` 相同，且
- `x XOR num1` 的值 **最小**

注意 `XOR` 是按位异或运算。

返回整数 `x` 。题目保证，对于生成的测试用例， `x` 是 **唯一确定** 的。

整数的 **置位数** 是其二进制表示中 `1` 的数目。

**示例 1：**

```
输入：num1 = 3, num2 = 5
输出：3
解释：
num1 和 num2 的二进制表示分别是 0011 和 0101 。
整数 3 的置位数与 num2 相同，且 3 XOR 3 = 0 是最小的。
```

**示例 2：**

```
输入：num1 = 1, num2 = 12
输出：3
解释：
num1 和 num2 的二进制表示分别是 0001 和 1100 。
整数 3 的置位数与 num2 相同，且 3 XOR 1 = 2 是最小的。
```

**提示：**

- `1 <= num1, num2 <= 109`

## English Statement

Given two positive integers `num1` and `num2`, find the positive integer `x` such that:

- `x` has the same number of set bits as `num2`, and
- The value `x XOR num1` is **minimal**.

Note that `XOR` is the bitwise XOR operation.

Return *the integer* `x`. The test cases are generated such that `x` is **uniquely determined**.

The number of **set bits** of an integer is the number of `1`'s in its binary representation.

**Example 1:**

```
Input: num1 = 3, num2 = 5
Output: 3
Explanation:
The binary representations of num1 and num2 are 0011 and 0101, respectively.
The integer 3 has the same number of set bits as num2, and the value 3 XOR 3 = 0 is minimal.
```

**Example 2:**

```
Input: num1 = 1, num2 = 12
Output: 3
Explanation:
The binary representations of num1 and num2 are 0001 and 1100, respectively.
The integer 3 has the same number of set bits as num2, and the value 3 XOR 1 = 2 is minimal.
```

**Constraints:**

- `1 <= num1, num2 <= 109`

## Hints

- To arrive at a small xor, try to turn off some bits from num1
- If there are still left bits to set, try to set them from the least significant bit

## Similar Questions

- [数组中两个数的最大异或值](https://leetcode.cn/problems/maximum-xor-of-two-numbers-in-an-array/) (Medium)
- [与数组中元素的最大异或值](https://leetcode.cn/problems/maximum-xor-with-an-element-from-array/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minimizeXor(self, num1: int, num2: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimizeXor(int num1, int num2) {
        
    }
};
```
