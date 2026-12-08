---
id: "面试题 17.06"
slug: "number-of-2s-in-range-lcci"
difficulty: "Hard"
category: "LCCI"
tags: ["recursion","math","dynamic-programming"]
ac_rate: 50.81042988019732
likes: 89
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-2s-in-range-lcci/"
leetcode_com_url: "https://leetcode.com/problems/number-of-2s-in-range-lcci/"
---

# 面试题 17.06. 2出现的次数 / Number Of 2s In Range LCCI

## 中文题目

编写一个方法，计算从 0 到 n (含 n) 中数字 2 出现的次数。

**示例：**

```
输入：25
输出：9
解释：(2, 12, 20, 21, 22, 23, 24, 25)(注意 22 应该算作两次)
```

提示：

- `n <= 10^9`

## English Statement

Write a method to count the number of 2s that appear in all the numbers between 0 and n (inclusive).

**Example:**

```
Input: 25
Output: 9
Explanation: (2, 12, 20, 21, 22, 23, 24, 25)(Note that 22 counts for two 2s.)
```

Note:

- `n <= 10^9`

## Hints

- 从蛮力解法开始。
- 不要计算每一个数中有多少个2，要一位数一位数地想，也就是说，首先计算(对于每个数字)第 1 位中有多少个 2，然后计算(对于每个数字)第 2 位中有多少个 2，再计算(对于每个数字)第 3 位中有多少个 2，以此类推。
- 是否有一种更快的方法来计算某一特定位在一个数值范围内有多少个 2?注意，任何位的大约 1/10 应该是 2，但这只是大概比例。如何将其表述得更准确些?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numberOf2sInRange(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOf2sInRange(int n) {
        
    }
};
```
