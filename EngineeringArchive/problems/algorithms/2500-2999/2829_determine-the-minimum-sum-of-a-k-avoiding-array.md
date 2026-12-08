---
id: "2829"
slug: "determine-the-minimum-sum-of-a-k-avoiding-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","math"]
ac_rate: 67.9128820193707
likes: 52
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/determine-the-minimum-sum-of-a-k-avoiding-array/"
leetcode_com_url: "https://leetcode.com/problems/determine-the-minimum-sum-of-a-k-avoiding-array/"
---

# 2829. k-avoiding 数组的最小总和 / Determine the Minimum Sum of a k-avoiding Array

## 中文题目

给你两个整数 `n` 和 `k` 。

对于一个由 **不同** 正整数组成的数组，如果其中不存在任何求和等于 k 的不同元素对，则称其为 **k-avoiding** 数组。

返回长度为 `n` 的 **k-avoiding** 数组的可能的最小总和。

**示例 1：**

```
输入：n = 5, k = 4
输出：18
解释：设若 k-avoiding 数组为 [1,2,4,5,6] ，其元素总和为 18 。
可以证明不存在总和小于 18 的 k-avoiding 数组。
```

**示例 2：**

```
输入：n = 2, k = 6
输出：3
解释：可以构造数组 [1,2] ，其元素总和为 3 。
可以证明不存在总和小于 3 的 k-avoiding 数组。 
```

**提示：**

- `1 <= n, k <= 50`

## English Statement

You are given two integers, `n` and `k`.

An array of **distinct** positive integers is called a **k-avoiding** array if there does not exist any pair of distinct elements that sum to `k`.

Return *the **minimum** possible sum of a k-avoiding array of length* `n`.

**Example 1:**

```
Input: n = 5, k = 4
Output: 18
Explanation: Consider the k-avoiding array [1,2,4,5,6], which has a sum of 18.
It can be proven that there is no k-avoiding array with a sum less than 18.
```

**Example 2:**

```
Input: n = 2, k = 6
Output: 3
Explanation: We can construct the array [1,2], which has a sum of 3.
It can be proven that there is no k-avoiding array with a sum less than 3.
```

**Constraints:**

- `1 <= n, k <= 50`

## Hints

- Try to start with the smallest possible integers.
- Check if the current number can be added to the array.
- To check if the current number can be added, keep track of already added numbers in a set.
- If the number `i` is added to the array, then `i + k` can not be added.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumSum(self, n: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumSum(int n, int k) {
        
    }
};
```
