---
id: "3411"
slug: "maximum-subarray-with-equal-products"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math","enumeration","number-theory","sliding-window"]
ac_rate: 63.753434065934066
likes: 28
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-subarray-with-equal-products/"
leetcode_com_url: "https://leetcode.com/problems/maximum-subarray-with-equal-products/"
---

# 3411. 最长乘积等价子数组 / Maximum Subarray With Equal Products

## 中文题目

给你一个由 **正整数** 组成的数组 `nums`。

如果一个数组 `arr` 满足 `prod(arr) == lcm(arr) * gcd(arr)`，则称其为 **乘积等价数组** ，其中：

- `prod(arr)` 表示 `arr` 中所有元素的乘积。
- `gcd(arr)` 表示 `arr` 中所有元素的最大公因数 (GCD)。
- `lcm(arr)` 表示 `arr` 中所有元素的最小公倍数 (LCM)。

返回数组 `nums` 的 **最长** **乘积等价 子数组** 的长度。

**示例 1：**

**输入：** nums = \[1,2,1,2,1,1,1\]

**输出：** 5

**解释：**

最长的乘积等价子数组是 `[1, 2, 1, 1, 1]`，其中 `prod([1, 2, 1, 1, 1]) = 2`， `gcd([1, 2, 1, 1, 1]) = 1`，以及 `lcm([1, 2, 1, 1, 1]) = 2`。

**示例 2：**

**输入：** nums = \[2,3,4,5,6\]

**输出：** 3

**解释：**

最长的乘积等价子数组是 `[3, 4, 5]`。

**示例 3：**

**输入：** nums = \[1,2,3,1,4,5,1\]

**输出：** 5

**提示：**

- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 10`

## English Statement

You are given an array of **positive** integers `nums`.

An array `arr` is called **product equivalent** if `prod(arr) == lcm(arr) * gcd(arr)`, where:

- `prod(arr)` is the product of all elements of `arr`.
- `gcd(arr)` is the GCD of all elements of `arr`.
- `lcm(arr)` is the LCM of all elements of `arr`.

Return the length of the **longest** **product equivalent** subarray of `nums`.

**Example 1:**

**Input:** nums = \[1,2,1,2,1,1,1\]

**Output:** 5

**Explanation:**

The longest product equivalent subarray is `[1, 2, 1, 1, 1]`, where `prod([1, 2, 1, 1, 1]) = 2`, `gcd([1, 2, 1, 1, 1]) = 1`, and `lcm([1, 2, 1, 1, 1]) = 2`.

**Example 2:**

**Input:** nums = \[2,3,4,5,6\]

**Output:** 3

**Explanation:**

The longest product equivalent subarray is `[3, 4, 5].`

**Example 3:**

**Input:** nums = \[1,2,3,1,4,5,1\]

**Output:** 5

**Constraints:**

- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 10`

## Hints

- What is the maximum possible lcm?

## Similar Questions

- [找出数组的最大公约数](https://leetcode.cn/problems/find-greatest-common-divisor-of-array/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maxLength(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxLength(vector<int>& nums) {
        
    }
};
```
