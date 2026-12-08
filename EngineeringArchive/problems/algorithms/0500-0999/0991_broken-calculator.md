---
id: "991"
slug: "broken-calculator"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","math"]
ac_rate: 54.61016845141297
likes: 217
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/broken-calculator/"
leetcode_com_url: "https://leetcode.com/problems/broken-calculator/"
---

# 991. 坏了的计算器 / Broken Calculator

## 中文题目

在显示着数字 `startValue` 的坏计算器上，我们可以执行以下两种操作：

- **双倍（Double）：**将显示屏上的数字乘 2；
- **递减（Decrement）：**将显示屏上的数字减 `1` 。

给定两个整数 `startValue` 和 `target` 。返回显示数字 `target` 所需的最小操作数。

**示例 1：**

```
输入：startValue = 2, target = 3
输出：2
解释：先进行双倍运算，然后再进行递减运算 {2 -> 4 -> 3}.
```

**示例 2：**

```
输入：startValue = 5, target = 8
输出：2
解释：先递减，再双倍 {5 -> 4 -> 8}.
```

**示例 3：**

```
输入：startValue = 3, target = 10
输出：3
解释：先双倍，然后递减，再双倍 {3 -> 6 -> 5 -> 10}.
```

**提示：**

- `1 <= startValue, target <= 109`

## English Statement

There is a broken calculator that has the integer `startValue` on its display initially. In one operation, you can:

- multiply the number on display by `2`, or
- subtract `1` from the number on display.

Given two integers `startValue` and `target`, return *the minimum number of operations needed to display* `target` *on the calculator*.

**Example 1:**

```
Input: startValue = 2, target = 3
Output: 2
Explanation: Use double operation and then decrement operation {2 -> 4 -> 3}.
```

**Example 2:**

```
Input: startValue = 5, target = 8
Output: 2
Explanation: Use decrement and then double {5 -> 4 -> 8}.
```

**Example 3:**

```
Input: startValue = 3, target = 10
Output: 3
Explanation: Use double, decrement and double {3 -> 6 -> 5 -> 10}.
```

**Constraints:**

- `1 <= startValue, target <= 109`

## Hints

_No hints available._

## Similar Questions

- [两个键的键盘](https://leetcode.cn/problems/2-keys-keyboard/) (Medium)
- [得到整数零需要执行的最少操作数](https://leetcode.cn/problems/minimum-operations-to-make-the-integer-zero/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def brokenCalc(self, startValue: int, target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int brokenCalc(int startValue, int target) {
        
    }
};
```
