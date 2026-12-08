---
id: "258"
slug: "add-digits"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","number-theory","simulation"]
ac_rate: 68.68285169003032
likes: 798
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/add-digits/"
leetcode_com_url: "https://leetcode.com/problems/add-digits/"
---

# 258. 各位相加 / Add Digits

## 中文题目

给定一个非负整数 `num`，反复将各个位上的数字相加，直到结果为一位数。返回这个结果。

**示例 1:**

```
输入: num = 38
输出: 2 
解释: 各位相加的过程为：
38 --> 3 + 8 --> 11
11 --> 1 + 1 --> 2
由于 2 是一位数，所以返回 2。
```

**示例 2:**

```
输入: num = 0
输出: 0
```

**提示：**

- `0 <= num <= 231 - 1`

**进阶：**你可以不使用循环或者递归，在 `O(1)` 时间复杂度内解决这个问题吗？

## English Statement

Given an integer `num`, repeatedly add all its digits until the result has only one digit, and return it.

**Example 1:**

```
Input: num = 38
Output: 2
Explanation: The process is
38 --> 3 + 8 --> 11
11 --> 1 + 1 --> 2 
Since 2 has only one digit, return it.
```

**Example 2:**

```
Input: num = 0
Output: 0
```

**Constraints:**

- `0 <= num <= 231 - 1`

**Follow up:** Could you do it without any loop/recursion in `O(1)` runtime?

## Hints

- A naive implementation of the above process is trivial. Could you come up with other methods?
- What are all the possible results?
- How do they occur, periodically or randomly?
- You may find this [Wikipedia article](https://en.wikipedia.org/wiki/Digital_root) useful.

## Similar Questions

- [快乐数](https://leetcode.cn/problems/happy-number/) (Easy)
- [最小元素各数位之和](https://leetcode.cn/problems/sum-of-digits-in-the-minimum-number/) (Easy)
- [字符串转化后的各位数字之和](https://leetcode.cn/problems/sum-of-digits-of-string-after-convert/) (Easy)
- [拆分数位后四位数字的最小和](https://leetcode.cn/problems/minimum-sum-of-four-digit-number-after-splitting-digits/) (Easy)
- [计算字符串的数字和](https://leetcode.cn/problems/calculate-digit-sum-of-a-string/) (Easy)
- [数组元素和与数字和的绝对差](https://leetcode.cn/problems/difference-between-element-sum-and-digit-sum-of-an-array/) (Easy)
- [交替数字和](https://leetcode.cn/problems/alternating-digit-sum/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def addDigits(self, num: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int addDigits(int num) {
        
    }
};
```
