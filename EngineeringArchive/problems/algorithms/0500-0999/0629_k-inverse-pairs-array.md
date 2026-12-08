---
id: "629"
slug: "k-inverse-pairs-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["dynamic-programming"]
ac_rate: 49.87439377551377
likes: 341
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/k-inverse-pairs-array/"
leetcode_com_url: "https://leetcode.com/problems/k-inverse-pairs-array/"
---

# 629. K 个逆序对数组 / K Inverse Pairs Array

## 中文题目

对于一个整数数组 `nums`，**逆序对**是一对满足 `0 <= i < j < nums.length` 且 `nums[i] > nums[j]`的整数对 `[i, j]` 。

给你两个整数 `n` 和 `k`，找出所有包含从 `1` 到 `n` 的数字，且恰好拥有 `k` 个 **逆序对** 的不同的数组的个数。由于答案可能很大，只需要返回对 `109 + 7` 取余的结果。

**示例 1：**

```
输入：n = 3, k = 0
输出：1
解释：
只有数组 [1,2,3] 包含了从1到3的整数并且正好拥有 0 个逆序对。
```

**示例 2：**

```
输入：n = 3, k = 1
输出：2
解释：
数组 [1,3,2] 和 [2,1,3] 都有 1 个逆序对。
```

**提示：**

- `1 <= n <= 1000`
- `0 <= k <= 1000`

## English Statement

For an integer array `nums`, an **inverse pair** is a pair of integers `[i, j]` where `0 <= i < j < nums.length` and `nums[i] > nums[j]`.

Given two integers n and k, return the number of different arrays consisting of numbers from `1` to `n` such that there are exactly `k` **inverse pairs**. Since the answer can be huge, return it **modulo** `109 + 7`.

**Example 1:**

```
Input: n = 3, k = 0
Output: 1
Explanation: Only the array [1,2,3] which consists of numbers from 1 to 3 has exactly 0 inverse pairs.
```

**Example 2:**

```
Input: n = 3, k = 1
Output: 2
Explanation: The array [1,3,2] and [2,1,3] have exactly 1 inverse pair.
```

**Constraints:**

- `1 <= n <= 1000`
- `0 <= k <= 1000`

## Hints

_No hints available._

## Similar Questions

- [统计逆序对的数目](https://leetcode.cn/problems/count-the-number-of-inversions/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def kInversePairs(self, n: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int kInversePairs(int n, int k) {
        
    }
};
```
