---
id: "3334"
slug: "find-the-maximum-factor-score-of-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","number-theory","least-common-multiple"]
ac_rate: 46.91256549881845
likes: 16
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-maximum-factor-score-of-array/"
leetcode_com_url: "https://leetcode.com/problems/find-the-maximum-factor-score-of-array/"
---

# 3334. 数组的最大因子得分 / Find the Maximum Factor Score of Array

## 中文题目

给你一个整数数组 `nums`。

**因子得分** 定义为数组所有元素的最小公倍数（LCM）与最大公约数（GCD）的 **乘积**。

在 **最多** 移除一个元素的情况下，返回 `nums` 的 **最大因子得分**。

**注意**，单个数字的 LCM 和 GCD 都是其本身，而 **空数组** 的因子得分为 0。

**示例 1：**

**输入：** nums = \[2,4,8,16\]

**输出：** 64

**解释：**

移除数字 2 后，剩余元素的 GCD 为 4，LCM 为 16，因此最大因子得分为 `4 * 16 = 64`。

**示例 2：**

**输入：** nums = \[1,2,3,4,5\]

**输出：** 60

**解释：**

无需移除任何元素即可获得最大因子得分 60。

**示例 3：**

**输入：** nums = \[3\]

**输出：** 9

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 30`

## English Statement

You are given an integer array `nums`.

The **factor score** of an array is defined as the *product* of the LCM and GCD of all elements of that array.

Return the **maximum factor score** of `nums` after removing **at most** one element from it.

**Note** that *both* the LCM and GCD of a single number are the number itself, and the *factor score* of an **empty** array is 0.

**Example 1:**

**Input:** nums = \[2,4,8,16\]

**Output:** 64

**Explanation:**

On removing 2, the GCD of the rest of the elements is 4 while the LCM is 16, which gives a maximum factor score of `4 * 16 = 64`.

**Example 2:**

**Input:** nums = \[1,2,3,4,5\]

**Output:** 60

**Explanation:**

The maximum factor score of 60 can be obtained without removing any elements.

**Example 3:**

**Input:** nums = \[3\]

**Output:** 9

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 30`

## Hints

- Use brute force approach with two loops.
- Optimize using prefix and suffix arrays.

## Similar Questions

- [字符串的最大公因子](https://leetcode.cn/problems/greatest-common-divisor-of-strings/) (Easy)
- [删除一个元素使数组严格递增](https://leetcode.cn/problems/remove-one-element-to-make-the-array-strictly-increasing/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maxScore(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxScore(vector<int>& nums) {
        
    }
};
```
