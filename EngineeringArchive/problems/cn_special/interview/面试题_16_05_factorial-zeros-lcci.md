---
id: "面试题 16.05"
slug: "factorial-zeros-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["math"]
ac_rate: 42.00025052341499
likes: 105
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/factorial-zeros-lcci/"
leetcode_com_url: "https://leetcode.com/problems/factorial-zeros-lcci/"
---

# 面试题 16.05. 阶乘尾数 / Factorial Zeros LCCI

## 中文题目

设计一个算法，算出 n 阶乘有多少个尾随零。

**示例 1：**

```
输入：3
输出：0
解释：3! = 6, 尾数中没有零。
```

**示例 2：**

```
输入：5
输出：1
解释：5! = 120, 尾数中有 1 个零.
```

**说明:** 你算法的时间复杂度应为 *O*(log *n*) 。

## English Statement

Write an algorithm which computes the number of trailing zeros in n factorial.

**Example 1:**

```
Input: 3
Output: 0
Explanation: 3! = 6, no trailing zero.
```

**Example 2:**

```
Input: 5
Output: 1
Explanation: 5! = 120, one trailing zero.
```

**Note:** Your solution should be in logarithmic time complexity.

## Hints

- 0如何变成n!？这是什么意思？
- n!中的每个0表示n能被10整除一次。这是什么意思？
- n!中每一个因子10都意味着n!能被5和2整除。
- 你能计算出5和2的因数的个数吗？需要两者都计算吗？
- 你是否考虑过25实际上记录了两次因数5？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def trailingZeroes(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int trailingZeroes(int n) {
        
    }
};
```
