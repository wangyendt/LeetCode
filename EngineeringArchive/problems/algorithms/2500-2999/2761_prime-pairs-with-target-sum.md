---
id: "2761"
slug: "prime-pairs-with-target-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","enumeration","number-theory"]
ac_rate: 39.42274521829123
likes: 22
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/prime-pairs-with-target-sum/"
leetcode_com_url: "https://leetcode.com/problems/prime-pairs-with-target-sum/"
---

# 2761. 和等于目标值的质数对 / Prime Pairs With Target Sum

## 中文题目

给你一个整数 `n` 。如果两个整数 `x` 和 `y` 满足下述条件，则认为二者形成一个质数对：

- `1 <= x <= y <= n`
- `x + y == n`
- `x` 和 `y` 都是质数

请你以二维有序列表的形式返回符合题目要求的所有 `[xi, yi]` ，列表需要按 `xi` 的 **非递减顺序** 排序。如果不存在符合要求的质数对，则返回一个空数组。

**注意：**质数是大于 `1` 的自然数，并且只有两个因子，即它本身和 `1` 。

**示例 1：**

```
输入：n = 10
输出：[[3,7],[5,5]]
解释：在这个例子中，存在满足条件的两个质数对。 
这两个质数对分别是 [3,7] 和 [5,5]，按照题面描述中的方式排序后返回。
```

**示例 2：**

```
输入：n = 2
输出：[]
解释：可以证明不存在和为 2 的质数对，所以返回一个空数组。 
```

**提示：**

- `1 <= n <= 106`

## English Statement

You are given an integer `n`. We say that two integers `x` and `y` form a prime number pair if:

- `1 <= x <= y <= n`
- `x + y == n`
- `x` and `y` are prime numbers

Return *the 2D sorted list of prime number pairs* `[xi, yi]`. The list should be sorted in **increasing** order of `xi`. If there are no prime number pairs at all, return *an empty array*.

**Note:** A prime number is a natural number greater than `1` with only two factors, itself and `1`.

**Example 1:**

```
Input: n = 10
Output: [[3,7],[5,5]]
Explanation: In this example, there are two prime pairs that satisfy the criteria. 
These pairs are [3,7] and [5,5], and we return them in the sorted order as described in the problem statement.
```

**Example 2:**

```
Input: n = 2
Output: []
Explanation: We can show that there is no prime number pair that gives a sum of 2, so we return an empty array. 
```

**Constraints:**

- `1 <= n <= 106`

## Hints

- Pre-compute all the prime numbers in the range \[1, n\] using a sieve, and store them in a data structure where they can be accessed in O(1) time.
- For x in the range \[2, n/2\], we can use the pre-computed list of prime numbers to check if both x and n - x are primes. If they are, we add them to the result.

## Similar Questions

- [计数质数](https://leetcode.cn/problems/count-primes/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findPrimePairs(self, n: int) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> findPrimePairs(int n) {
        
    }
};
```
