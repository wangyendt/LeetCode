---
id: "728"
slug: "self-dividing-numbers"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 75.86526407587071
likes: 284
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/self-dividing-numbers/"
leetcode_com_url: "https://leetcode.com/problems/self-dividing-numbers/"
---

# 728. 自除数 / Self Dividing Numbers

## 中文题目

**自除数** 是指可以被它包含的每一位数整除的数。

- 例如，`128` 是一个 **自除数** ，因为 `128 % 1 == 0`，`128 % 2 == 0`，`128 % 8 == 0`。

**自除数** 不允许包含 0 。

给定两个整数 `left` 和 `right` ，返回一个列表，*列表的元素是范围 `[left, right]`（包括两个端点）内所有的 **自除数*** 。

**示例 1：**

```
输入：left = 1, right = 22
输出：[1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 15, 22]
```

**示例 2:**

```
输入：left = 47, right = 85
输出：[48,55,66,77]
```

**提示：**

- `1 <= left <= right <= 104`

## English Statement

A **self-dividing number** is a number that is divisible by every digit it contains.

- For example, `128` is **a self-dividing number** because `128 % 1 == 0`, `128 % 2 == 0`, and `128 % 8 == 0`.

A **self-dividing number** is not allowed to contain the digit zero.

Given two integers `left` and `right`, return *a list of all the **self-dividing numbers** in the range* `[left, right]` (both **inclusive**).

**Example 1:**

```
Input: left = 1, right = 22
Output: [1,2,3,4,5,6,7,8,9,11,12,15,22]
```

**Example 2:**

```
Input: left = 47, right = 85
Output: [48,55,66,77]
```

**Constraints:**

- `1 <= left <= right <= 104`

## Hints

- For each number in the range, check whether it is self dividing by converting that number to a character array (or string in Python), then checking that each digit is nonzero and divides the original number.

## Similar Questions

- [完美数](https://leetcode.cn/problems/perfect-number/) (Easy)
- [判断一个数的数字计数是否等于数位的值](https://leetcode.cn/problems/check-if-number-has-equal-digit-count-and-digit-value/) (Easy)
- [统计能整除数字的位数](https://leetcode.cn/problems/count-the-digits-that-divide-a-number/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> selfDividingNumbers(int left, int right) {
        
    }
};
```
