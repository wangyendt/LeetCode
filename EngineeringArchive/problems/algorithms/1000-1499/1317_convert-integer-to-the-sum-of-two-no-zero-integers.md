---
id: "1317"
slug: "convert-integer-to-the-sum-of-two-no-zero-integers"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 63.74657030647562
likes: 65
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/convert-integer-to-the-sum-of-two-no-zero-integers/"
leetcode_com_url: "https://leetcode.com/problems/convert-integer-to-the-sum-of-two-no-zero-integers/"
---

# 1317. 将整数转换为两个无零整数的和 / Convert Integer to the Sum of Two No-Zero Integers

## 中文题目

「无零整数」是十进制表示中 **不含任何 0** 的正整数。

给你一个整数 `n`，请你返回一个 **由两个整数组成的列表** `[a, b]`，满足：

- `a` 和 `b` 都是无零整数
- `a + b = n`

题目数据保证至少有一个有效的解决方案。

如果存在多个有效解决方案，你可以返回其中任意一个。

**示例 1：**

```
输入：n = 2
输出：[1,1]
解释：a = 1, b = 1。a + b = n 并且 a 和 b 的十进制表示形式都不包含任何 0。
```

**示例 2：**

```
输入：n = 11
输出：[2,9]
```

**示例 3：**

```
输入：n = 10000
输出：[1,9999]
```

**示例 4：**

```
输入：n = 69
输出：[1,68]
```

**示例 5：**

```
输入：n = 1010
输出：[11,999]
```

**提示：**

- `2 <= n <= 104`

## English Statement

**No-Zero integer** is a positive integer that **does not contain any `0`** in its decimal representation.

Given an integer `n`, return *a list of two integers* `[a, b]` *where*:

- `a` and `b` are **No-Zero integers**.
- `a + b = n`

The test cases are generated so that there is at least one valid solution. If there are many valid solutions, you can return any of them.

**Example 1:**

```
Input: n = 2
Output: [1,1]
Explanation: Let a = 1 and b = 1.
Both a and b are no-zero integers, and a + b = 2 = n.
```

**Example 2:**

```
Input: n = 11
Output: [2,9]
Explanation: Let a = 2 and b = 9.
Both a and b are no-zero integers, and a + b = 11 = n.
Note that there are other valid answers as [8, 3] that can be accepted.
```

**Constraints:**

- `2 <= n <= 104`

## Hints

- Loop through all elements from 1 to n.
- Choose A = i and B = n - i then check if A and B are both No-Zero integers.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def getNoZeroIntegers(self, n: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> getNoZeroIntegers(int n) {
        
    }
};
```
