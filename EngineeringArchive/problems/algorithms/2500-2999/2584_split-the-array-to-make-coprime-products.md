---
id: "2584"
slug: "split-the-array-to-make-coprime-products"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","math","number-theory","prime-factorization"]
ac_rate: 29.211695040710584
likes: 46
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/split-the-array-to-make-coprime-products/"
leetcode_com_url: "https://leetcode.com/problems/split-the-array-to-make-coprime-products/"
---

# 2584. 分割数组使乘积互质 / Split the Array to Make Coprime Products

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` ，下标从 **0** 开始。

如果在下标 `i` 处 **分割** 数组，其中 `0 <= i <= n - 2` ，使前 `i + 1` 个元素的乘积和剩余元素的乘积互质，则认为该分割 **有效** 。

- 例如，如果 `nums = [2, 3, 3]` ，那么在下标 `i = 0` 处的分割有效，因为 `2` 和 `9` 互质，而在下标 `i = 1` 处的分割无效，因为 `6` 和 `3` 不互质。在下标 `i = 2` 处的分割也无效，因为 `i == n - 1` 。

返回可以有效分割数组的最小下标 `i` ，如果不存在有效分割，则返回 `-1` 。

当且仅当 `gcd(val1, val2) == 1` 成立时，`val1` 和 `val2` 这两个值才是互质的，其中 `gcd(val1, val2)` 表示 `val1` 和 `val2` 的最大公约数。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/12/14/second.PNG)

```
输入：nums = [4,7,8,15,3,5]
输出：2
解释：上表展示了每个下标 i 处的前 i + 1 个元素的乘积、剩余元素的乘积和它们的最大公约数的值。
唯一一个有效分割位于下标 2 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/12/14/capture.PNG)

```
输入：nums = [4,7,15,8,3,5]
输出：-1
解释：上表展示了每个下标 i 处的前 i + 1 个元素的乘积、剩余元素的乘积和它们的最大公约数的值。
不存在有效分割。
```

**提示：**

- `n == nums.length`
- `1 <= n <= 104`
- `1 <= nums[i] <= 106`

## English Statement

You are given a **0-indexed** integer array `nums` of length `n`.

A **split** at an index `i` where `0 <= i <= n - 2` is called **valid** if the product of the first `i + 1` elements and the product of the remaining elements are coprime.

- For example, if `nums = [2, 3, 3]`, then a split at the index `i = 0` is valid because `2` and `9` are coprime, while a split at the index `i = 1` is not valid because `6` and `3` are not coprime. A split at the index `i = 2` is not valid because `i == n - 1`.

Return *the smallest index* `i` *at which the array can be split validly or* `-1` *if there is no such split*.

Two values `val1` and `val2` are coprime if `gcd(val1, val2) == 1` where `gcd(val1, val2)` is the greatest common divisor of `val1` and `val2`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/12/14/second.PNG)

```
Input: nums = [4,7,8,15,3,5]
Output: 2
Explanation: The table above shows the values of the product of the first i + 1 elements, the remaining elements, and their gcd at each index i.
The only valid split is at index 2.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/12/14/capture.PNG)

```
Input: nums = [4,7,15,8,3,5]
Output: -1
Explanation: The table above shows the values of the product of the first i + 1 elements, the remaining elements, and their gcd at each index i.
There is no valid split.
```

**Constraints:**

- `n == nums.length`
- `1 <= n <= 104`
- `1 <= nums[i] <= 106`

## Hints

- Two numbers with GCD equal to 1 have no common prime divisor.
- Find the prime factorization of the left and right sides and check if they share a prime divisor.

## Similar Questions

- [替换数组中的非互质数](https://leetcode.cn/problems/replace-non-coprime-numbers-in-array/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def findValidSplit(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findValidSplit(vector<int>& nums) {
        
    }
};
```
