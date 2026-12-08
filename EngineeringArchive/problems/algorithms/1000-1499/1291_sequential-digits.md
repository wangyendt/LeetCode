---
id: "1291"
slug: "sequential-digits"
difficulty: "Medium"
category: "Algorithms"
tags: ["enumeration"]
ac_rate: 61.484050312388185
likes: 93
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sequential-digits/"
leetcode_com_url: "https://leetcode.com/problems/sequential-digits/"
---

# 1291. 顺次数 / Sequential Digits

## 中文题目

我们定义「顺次数」为：每一位上的数字都比前一位上的数字大 `1` 的整数。

请你返回由 `[low, high]` 范围内所有顺次数组成的 **有序** 列表（从小到大排序）。

**示例 1：**

```
输入：low = 100, high = 300
输出：[123,234]
```

**示例 2：**

```
输入：low = 1000, high = 13000
输出：[1234,2345,3456,4567,5678,6789,12345]
```

**提示：**

- `10 <= low <= high <= 10^9`

## English Statement

An integer has *sequential digits* if and only if each digit in the number is one more than the previous digit.

Return a **sorted** list of all the integers in the range `[low, high]` inclusive that have sequential digits.

**Example 1:**

```
Input: low = 100, high = 300
Output: [123,234]
```

**Example 2:**

```
Input: low = 1000, high = 13000
Output: [1234,2345,3456,4567,5678,6789,12345]
```

**Constraints:**

- `10 <= low <= high <= 10^9`

## Hints

- Generate all numbers with sequential digits and check if they are in the given range.
- Fix the starting digit then do a recursion that tries to append all valid digits.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sequentialDigits(self, low: int, high: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> sequentialDigits(int low, int high) {
        
    }
};
```
