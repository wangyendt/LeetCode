---
id: "372"
slug: "super-pow"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","divide-and-conquer","eulers-totient-function","eulers-theorem"]
ac_rate: 56.14862353010233
likes: 364
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/super-pow/"
leetcode_com_url: "https://leetcode.com/problems/super-pow/"
---

# 372. 超级次方 / Super Pow

## 中文题目

你的任务是计算 `ab` 对 `1337` 取模，`a` 是一个正整数，`b` 是一个非常大的正整数且会以数组形式给出。

**示例 1：**

**输入：** a = 2, b = \[3\]

**输出：** 8

**解释：**

数组 `b = [3]` 表示指数 3。因此，`a3 = 23 = 8`，所以结果为 8。

**示例 2：**

**输入：** a = 2, b = \[1,0\]

**输出：** 1024

**解释：**

数组 `b = [1, 0]` 表示指数 10。因此，`a10 = 210 = 1024`，所以结果为 1024。

**示例 3：**

**输入：** a = 1, b = \[4,3,3,8,5,2\]

**输出：** 1

**解释：**

数组 `b = [4, 3, 3, 8, 5, 2]` 表示一个正整数指数。由于 `a = 1`，1 的任意正整数次幂都等于 1。因此，结果为 1。

**提示：**

- `1 <= a <= 231 - 1`
- `1 <= b.length <= 2000`
- `0 <= b[i] <= 9`
- `b` 不含前导 0

## English Statement

Your task is to calculate `ab` mod `1337` where `a` is a positive integer and `b` is an extremely large positive integer given in the form of an array.

**Example 1:**

**Input:** a = 2, b = \[3\]

**Output:** 8

**Explanation:**

The array `b = [3]` represents the exponent 3. Therefore, `a3 = 23 = 8`, so the result is 8.

**Example 2:**

**Input:** a = 2, b = \[1,0\]

**Output:** 1024

**Explanation:**

The array `b = [1, 0]` represents the exponent 10. Therefore, `a10 = 210 = 1024`, so the result is 1024.

**Example 3:**

**Input:** a = 1, b = \[4,3,3,8,5,2\]

**Output:** 1

**Explanation:**

The array `b = [4, 3, 3, 8, 5, 2]` represents a positive exponent. Since `a = 1`, any positive power of 1 is 1. Therefore, the result is 1.

**Constraints:**

- `1 <= a <= 231 - 1`
- `1 <= b.length <= 2000`
- `0 <= b[i] <= 9`
- `b` does not contain leading zeros.

## Hints

_No hints available._

## Similar Questions

- [Pow(x, n)](https://leetcode.cn/problems/powx-n/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def superPow(self, a: int, b: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int superPow(int a, vector<int>& b) {
        
    }
};
```
