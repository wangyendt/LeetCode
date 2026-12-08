---
id: "2919"
slug: "minimum-increment-operations-to-make-array-beautiful"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 44.76527204871341
likes: 58
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-increment-operations-to-make-array-beautiful/"
leetcode_com_url: "https://leetcode.com/problems/minimum-increment-operations-to-make-array-beautiful/"
---

# 2919. 使数组变美的最小增量运算数 / Minimum Increment Operations to Make Array Beautiful

## 中文题目

给定一个长度为 `n`、下标从 **0** 开始的整数数组 `nums` 和一个整数 `k`。

你可以执行以下 **递增** 操作 **任意** 次（**包括零次**）：

- 选择一个在范围 `[0, n - 1]` 内的下标 `i`，将 `nums[i]` 增加 1。

如果对于 **每个** 长度为 3 或 **更长** 的 **子数组**，其 **最大** 元素都 **大于或等于** `k`，则认为该数组是 **美丽数组**。

返回使 `nums` 成为 **美丽数组** 所需的 **最少** 递增操作次数。

子数组是数组中一段连续且 **非空** 的元素序列。

**示例 1：**

```
输入：nums = [2,3,0,0,2], k = 4
输出：3
解释：我们可以执行以下递增操作，使 nums 成为美丽数组：
选择下标 i = 1，将 nums[1] 增加 1 -> [2,4,0,0,2]。
选择下标 i = 4，将 nums[4] 增加 1 -> [2,4,0,0,3]。
选择下标 i = 4，将 nums[4] 增加 1 -> [2,4,0,0,4]。
长度为 3 或更长的子数组有：[2,4,0]、[4,0,0]、[0,0,4]、[2,4,0,0]、[4,0,0,4]、[2,4,0,0,4]。
在所有这些子数组中，最大元素都等于 k = 4，因此 nums 现在是美丽数组。
可以证明，无法通过少于 3 次递增操作使 nums 成为美丽数组。
因此，答案为 3。
```

**示例 2：**

```
输入：nums = [0,1,3,3], k = 5
输出：2
解释：我们可以执行以下递增操作，使 nums 成为美丽数组：
选择下标 i = 2，将 nums[2] 增加 1 -> [0,1,4,3]。
选择下标 i = 2，将 nums[2] 增加 1 -> [0,1,5,3]。
长度为 3 或更长的子数组有：[0,1,5]、[1,5,3]、[0,1,5,3]。
在所有这些子数组中，最大元素都等于 k = 5，因此 nums 现在是美丽数组。
可以证明，无法通过少于 2 次递增操作使 nums 成为美丽数组。
因此，答案为 2。
```

**示例 3：**

```
输入：nums = [1,1,2], k = 1
输出：0
解释：在这个示例中，唯一一个长度为 3 或更长的子数组是 [1,1,2]。
其最大元素为 2，已经大于 k = 1，因此不需要执行任何递增操作。
所以，答案为 0。
```

**提示：**

- `3 <= n == nums.length <= 105`
- `0 <= nums[i] <= 109`
- `0 <= k <= 109`

## English Statement

You are given a **0-indexed** integer array `nums` having length `n`, and an integer `k`.

You can perform the following **increment** operation **any** number of times (**including zero**):

- Choose an index `i` in the range `[0, n - 1]`, and increase `nums[i]` by 1.

An array is considered **beautiful** if, for **every** **subarray** with a size of 3 or **more**, its **maximum** element is **greater than or equal** to `k`.

Return an integer denoting the **minimum** number of increment operations needed to make `nums` **beautiful**.

A subarray is a contiguous **non-empty** sequence of elements within an array.

**Example 1:**

```
Input: nums = [2,3,0,0,2], k = 4
Output: 3
Explanation: We can perform the following increment operations to make nums beautiful:
Choose index i = 1 and increase nums[1] by 1 -> [2,4,0,0,2].
Choose index i = 4 and increase nums[4] by 1 -> [2,4,0,0,3].
Choose index i = 4 and increase nums[4] by 1 -> [2,4,0,0,4].
The subarrays with a size of 3 or more are: [2,4,0], [4,0,0], [0,0,4], [2,4,0,0], [4,0,0,4], [2,4,0,0,4].
In all the subarrays, the maximum element is equal to k = 4, so nums is now beautiful.
It can be shown that nums cannot be made beautiful with fewer than 3 increment operations.
Hence, the answer is 3.
```

**Example 2:**

```
Input: nums = [0,1,3,3], k = 5
Output: 2
Explanation: We can perform the following increment operations to make nums beautiful:
Choose index i = 2 and increase nums[2] by 1 -> [0,1,4,3].
Choose index i = 2 and increase nums[2] by 1 -> [0,1,5,3].
The subarrays with a size of 3 or more are: [0,1,5], [1,5,3], [0,1,5,3].
In all the subarrays, the maximum element is equal to k = 5, so nums is now beautiful.
It can be shown that nums cannot be made beautiful with fewer than 2 increment operations.
Hence, the answer is 2.
```

**Example 3:**

```
Input: nums = [1,1,2], k = 1
Output: 0
Explanation: The only subarray with a size of 3 or more in this example is [1,1,2].
The maximum element, 2, is already greater than k = 1, so we don't need any increment operation.
Hence, the answer is 0.
```

**Constraints:**

- `3 <= n == nums.length <= 105`
- `0 <= nums[i] <= 109`
- `0 <= k <= 109`

## Hints

- There needs to be at least one value among `3` consecutive values in the array that is greater than or equal to `k`.
- The problem can be solved using dynamic programming.
- Let `dp[i]` be the minimum number of increment operations required to make the subarray consisting of the first `i` values beautiful, while also having the value at `nums[i] >= k`.
- `dp[0] = max(0, k - nums[0])`, `dp[1] = max(0, k - nums[1])`, and `dp[2] = max(0, k - nums[2])`.
- `dp[i] = max(0, k - nums[i]) + min(dp[i - 1], dp[i - 2], dp[i - 3])` for `i` in the range `[3, n - 1]`.
- The answer to the problem is `min(dp[n - 1], dp[n - 2], dp[n - 3])`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minIncrementOperations(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minIncrementOperations(vector<int>& nums, int k) {
        
    }
};
```
