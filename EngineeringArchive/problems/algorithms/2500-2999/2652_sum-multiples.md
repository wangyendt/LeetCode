---
id: "2652"
slug: "sum-multiples"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 77.55900901654427
likes: 85
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sum-multiples/"
leetcode_com_url: "https://leetcode.com/problems/sum-multiples/"
---

# 2652. 倍数求和 / Sum Multiples

## 中文题目

给你一个正整数 `n` ，请你计算在 `[1，n]` 范围内能被 `3`、`5`、`7` 整除的所有整数之和。

返回一个整数，用于表示给定范围内所有满足约束条件的数字之和。

**示例 1：**

```
输入：n = 7
输出：21
解释：在 [1, 7] 范围内能被 3、5、7 整除的所有整数分别是 3、5、6、7 。数字之和为 21。
```

**示例 2：**

```
输入：n = 10
输出：40
解释：在 [1, 10] 范围内能被 3、5、7 整除的所有整数分别是 3、5、6、7、9、10 。数字之和为 40。
```

**示例 3：**

```
输入：n = 9
输出：30
解释：在 [1, 9] 范围内能被 3、5、7 整除的所有整数分别是 3、5、6、7、9 。数字之和为 30。
```

**提示：**

- `1 <= n <= 103`

## English Statement

Given a positive integer `n`, find the sum of all integers in the range `[1, n]` **inclusive** that are divisible by `3`, `5`, or `7`.

Return *an integer denoting the sum of all numbers in the given range satisfying the constraint.*

**Example 1:**

```
Input: n = 7
Output: 21
Explanation: Numbers in the range [1, 7] that are divisible by 3, 5, or 7 are 3, 5, 6, 7. The sum of these numbers is 21.
```

**Example 2:**

```
Input: n = 10
Output: 40
Explanation: Numbers in the range [1, 10] that are divisible by 3, 5, or 7 are 3, 5, 6, 7, 9, 10. The sum of these numbers is 40.
```

**Example 3:**

```
Input: n = 9
Output: 30
Explanation: Numbers in the range [1, 9] that are divisible by 3, 5, or 7 are 3, 5, 6, 7, 9. The sum of these numbers is 30.
```

**Constraints:**

- `1 <= n <= 103`

## Hints

- Iterate through the range 1 to n and count numbers divisible by either 3, 5, or 7.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sumOfMultiples(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumOfMultiples(int n) {
        
    }
};
```
