---
id: "1414"
slug: "find-the-minimum-number-of-fibonacci-numbers-whose-sum-is-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","math"]
ac_rate: 70.58184704064158
likes: 161
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-the-minimum-number-of-fibonacci-numbers-whose-sum-is-k/"
leetcode_com_url: "https://leetcode.com/problems/find-the-minimum-number-of-fibonacci-numbers-whose-sum-is-k/"
---

# 1414. 和为 K 的最少斐波那契数字数目 / Find the Minimum Number of Fibonacci Numbers Whose Sum Is K

## 中文题目

给你数字 `k` ，请你返回和为 `k` 的斐波那契数字的最少数目，其中，每个斐波那契数字都可以被使用多次。

斐波那契数字定义为：

- F<sub>1</sub> = 1
- F<sub>2</sub> = 1
- F<sub>n</sub> = F<sub>n-1</sub> + F<sub>n-2</sub> ， 其中 n > 2 。

数据保证对于给定的 `k` ，一定能找到可行解。

**示例 1：**

```
输入：k = 7
输出：2 
解释：斐波那契数字为：1，1，2，3，5，8，13，……
对于 k = 7 ，我们可以得到 2 + 5 = 7 。
```

**示例 2：**

```
输入：k = 10
输出：2 
解释：对于 k = 10 ，我们可以得到 2 + 8 = 10 。
```

**示例 3：**

```
输入：k = 19
输出：3 
解释：对于 k = 19 ，我们可以得到 1 + 5 + 13 = 19 。
```

**提示：**

- `1 <= k <= 10^9`

## English Statement

Given an integer `k`, *return the minimum number of Fibonacci numbers whose sum is equal to* `k`. The same Fibonacci number can be used multiple times.

The Fibonacci numbers are defined as:

- `F1 = 1`
- `F2 = 1`
- `Fn = Fn-1 + Fn-2` for `n > 2.`

It is guaranteed that for the given constraints we can always find such Fibonacci numbers that sum up to `k`.

**Example 1:**

```
Input: k = 7
Output: 2 
Explanation: The Fibonacci numbers are: 1, 1, 2, 3, 5, 8, 13, ... 
For k = 7 we can use 2 + 5 = 7.
```

**Example 2:**

```
Input: k = 10
Output: 2 
Explanation: For k = 10 we can use 2 + 8 = 10.
```

**Example 3:**

```
Input: k = 19
Output: 3 
Explanation: For k = 19 we can use 1 + 5 + 13 = 19.
```

**Constraints:**

- `1 <= k <= 109`

## Hints

- Generate all Fibonacci numbers up to the limit (they are few).
- Use greedy solution, taking at every time the greatest Fibonacci number which is smaller than or equal to the current number. Subtract this Fibonacci number from the current number and repeat again the process.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findMinFibonacciNumbers(self, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findMinFibonacciNumbers(int k) {
        
    }
};
```
