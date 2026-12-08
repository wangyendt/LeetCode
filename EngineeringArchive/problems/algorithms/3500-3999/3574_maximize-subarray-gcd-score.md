---
id: "3574"
slug: "maximize-subarray-gcd-score"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","math","enumeration","number-theory"]
ac_rate: 46.637671462027434
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-subarray-gcd-score/"
leetcode_com_url: "https://leetcode.com/problems/maximize-subarray-gcd-score/"
---

# 3574. 最大子数组 GCD 分数 / Maximize Subarray GCD Score

## 中文题目

给你一个正整数数组 `nums` 和一个整数 `k`。

你最多可以执行 `k` 次操作。在每次操作中，你可以选择数组中的一个元素并将其值 **翻倍** 。每个元素 **最多** 只能翻倍一次。

连续 **子数组** 的 **分数** 定义为其所有元素的最大公约数 (GCD) 与子数组长度的 **乘积** 。

你的任务是返回修改后数组中选择一个连续子数组可以获得的最大 **分数** 。

**注意：**

- **子数组** 是数组中连续的元素序列。
- 数组的 **最大公约数 (GCD)** 是能整除数组所有元素的最大整数。

**示例 1:**

**输入:** nums = \[2,4\], k = 1

**输出:** 8

**解释:**

- 使用一次操作将 `nums[0]` 翻倍到 4。修改后的数组变为 `[4, 4]`。
- 子数组 `[4, 4]` 的 GCD 是 4，长度是 2。
- 因此，最大可能分数是 `2 × 4 = 8`。

**示例 2:**

**输入:** nums = \[3,5,7\], k = 2

**输出:** 14

**解释:**

- 使用一次操作将 `nums[2]` 翻倍到 14。修改后的数组变为 `[3, 5, 14]`。
- 子数组 `[14]` 的 GCD 是 14，长度是 1。
- 因此，最大可能分数是 `1 × 14 = 14`。

**示例 3:**

**输入:** nums = \[5,5,5\], k = 1

**输出:** 15

**解释:**

- 子数组 `[5, 5, 5]` 的 GCD 是 5，长度是 3。
- 因为翻倍任何元素都不能提高分数，所以最大分数是 `3 × 5 = 15`。

**提示：**

- `1 <= n == nums.length <= 1500`
- `1 <= nums[i] <= 109`
- `1 <= k <= n`

## English Statement

You are given an array of positive integers `nums` and an integer `k`.

You may perform at most `k` operations. In each operation, you can choose one element in the array and **double** its value. Each element can be doubled **at most** once.

The **score** of a contiguous **subarray** is defined as the **product** of its length and the *greatest common divisor (GCD)* of all its elements.

Your task is to return the **maximum** **score** that can be achieved by selecting a contiguous subarray from the modified array.

**Note:**

- The **greatest common divisor (GCD)** of an array is the largest integer that evenly divides all the array elements.

**Example 1:**

**Input:** nums = \[2,4\], k = 1

**Output:** 8

**Explanation:**

- Double `nums[0]` to 4 using one operation. The modified array becomes `[4, 4]`.
- The GCD of the subarray `[4, 4]` is 4, and the length is 2.
- Thus, the maximum possible score is `2 × 4 = 8`.

**Example 2:**

**Input:** nums = \[3,5,7\], k = 2

**Output:** 14

**Explanation:**

- Double `nums[2]` to 14 using one operation. The modified array becomes `[3, 5, 14]`.
- The GCD of the subarray `[14]` is 14, and the length is 1.
- Thus, the maximum possible score is `1 × 14 = 14`.

**Example 3:**

**Input:** nums = \[5,5,5\], k = 1

**Output:** 15

**Explanation:**

- The subarray `[5, 5, 5]` has a GCD of 5, and its length is 3.
- Since doubling any element doesn't improve the score, the maximum score is `3 × 5 = 15`.

**Constraints:**

- `1 <= n == nums.length <= 1500`
- `1 <= nums[i] <= 109`
- `1 <= k <= n`

## Hints

- Try iterating over the subarrays
- Handle the 2s in the factors of elements separately

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxGCDScore(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxGCDScore(vector<int>& nums, int k) {
        
    }
};
```
