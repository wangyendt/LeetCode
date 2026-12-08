---
id: "面试题 16.01"
slug: "swap-numbers-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["bit-manipulation","math"]
ac_rate: 80.17021678255671
likes: 112
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/swap-numbers-lcci/"
leetcode_com_url: "https://leetcode.com/problems/swap-numbers-lcci/"
---

# 面试题 16.01. 交换数字 / Swap Numbers LCCI

## 中文题目

编写一个函数，不用临时变量，直接交换`numbers = [a, b]`中`a`与`b`的值。

**示例：**

```
输入: numbers = [1,2]
输出: [2,1]
```

**提示：**

- `numbers.length == 2`
- `-2147483647 <= numbers[i] <= 2147483647`

## English Statement

Write a function to swap a number in place (that is, without temporary variables).

**Example:**

```
Input: numbers = [1,2]
Output: [2,1]
```

**Note:**

- `numbers.length == 2`
- `-2147483647 <= numbers[i] <= 2147483647`

## Hints

- 尝试在数轴上画出a和b两个数字。
- 定义diff为a和b之间的差。你能以某种方式使用diff吗？那么你能去掉这个临时变量吗？
- 你也可以尝试使用XOR。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def swapNumbers(self, numbers: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> swapNumbers(vector<int>& numbers) {
        
    }
};
```
