---
id: "306"
slug: "additive-number"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","backtracking"]
ac_rate: 37.63518470312611
likes: 477
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/additive-number/"
leetcode_com_url: "https://leetcode.com/problems/additive-number/"
---

# 306. 累加数 / Additive Number

## 中文题目

**累加数** 是一个字符串，组成它的数字可以形成累加序列。

一个有效的 **累加序列** 必须 **至少** 包含 3 个数。除了最开始的两个数以外，序列中的每个后续数字必须是它之前两个数字之和。

给你一个只包含数字 `'0'-'9'` 的字符串，编写一个算法来判断给定输入是否是 **累加数** 。如果是，返回 `true` ；否则，返回 `false` 。

**说明：**累加序列里的数，除数字 0 之外，**不会** 以 0 开头，所以不会出现 `1, 2, 03` 或者 `1, 02, 3` 的情况。

**示例 1：**

```
输入："112358"
输出：true 
解释：累加序列为: 1, 1, 2, 3, 5, 8 。1 + 1 = 2, 1 + 2 = 3, 2 + 3 = 5, 3 + 5 = 8
```

**示例 2：**

```
输入："199100199"
输出：true 
解释：累加序列为: 1, 99, 100, 199。1 + 99 = 100, 99 + 100 = 199
```

**提示：**

- `1 <= num.length <= 35`
- `num` 仅由数字（`0` - `9`）组成

**进阶：**你计划如何处理由过大的整数输入导致的溢出?

## English Statement

An **additive number** is a string whose digits can form an **additive sequence**.

A valid **additive sequence** should contain **at least** three numbers. Except for the first two numbers, each subsequent number in the sequence must be the sum of the preceding two.

Given a string containing only digits, return `true` if it is an **additive number** or `false` otherwise.

**Note:** Numbers in the additive sequence **cannot** have leading zeros, so sequence `1, 2, 03` or `1, 02, 3` is invalid.

**Example 1:**

```
Input: "112358"
Output: true
Explanation: 
The digits can form an additive sequence: 1, 1, 2, 3, 5, 8. 
1 + 1 = 2, 1 + 2 = 3, 2 + 3 = 5, 3 + 5 = 8
```

**Example 2:**

```
Input: "199100199"
Output: true
Explanation: 
The additive sequence is: 1, 99, 100, 199. 
1 + 99 = 100, 99 + 100 = 199
```

**Constraints:**

- `1 <= num.length <= 35`
- `num` consists only of digits.

**Follow up:** How would you handle overflow for very large input integers?

## Hints

_No hints available._

## Similar Questions

- [将数组拆分成斐波那契序列](https://leetcode.cn/problems/split-array-into-fibonacci-sequence/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def isAdditiveNumber(self, num: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isAdditiveNumber(string num) {
        
    }
};
```
