---
id: "3224"
slug: "minimum-array-changes-to-make-differences-equal"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","prefix-sum"]
ac_rate: 29.9688653971472
likes: 27
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-array-changes-to-make-differences-equal/"
leetcode_com_url: "https://leetcode.com/problems/minimum-array-changes-to-make-differences-equal/"
---

# 3224. 使差值相等的最少数组改动次数 / Minimum Array Changes to Make Differences Equal

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` ，`n` 是 **偶数** ，同时给你一个整数 `k` 。

你可以对数组进行一些操作。每次操作中，你可以将数组中 **任一** 元素替换为 `0` 到 `k` 之间的 **任一** 整数。

执行完所有操作以后，你需要确保最后得到的数组满足以下条件：

- 存在一个整数 `X` ，满足对于所有的 `(0 <= i < n)` 都有 `abs(a[i] - a[n - i - 1]) = X` 。

请你返回满足以上条件 **最少** 修改次数。

**示例 1：**

**输入：**nums = \[1,0,1,2,4,3\], k = 4

**输出：**2

**解释：**  
 我们可以执行以下操作：

- 将 `nums[1]` 变为 2 ，结果数组为 `nums = [1,2,1,2,4,3]` 。
- 将 `nums[3]` 变为 3 ，结果数组为 `nums = [1,2,1,3,4,3]` 。

整数 `X` 为 2 。

**示例 2：**

**输入：**nums = \[0,1,2,3,3,6,5,4\], k = 6

**输出：**2

**解释：**  
 我们可以执行以下操作：

- 将 `nums[3]` 变为 0 ，结果数组为 `nums = [0,1,2,0,3,6,5,4]` 。
- 将 `nums[4]` 变为 4 ，结果数组为 `nums = [0,1,2,0,4,6,5,4]` 。

整数 `X` 为 4 。

**提示：**

- `2 <= n == nums.length <= 105`
- `n` 是偶数。
- `0 <= nums[i] <= k <= 105`

## English Statement

You are given an integer array `nums` of size `n` where `n` is **even**, and an integer `k`.

You can perform some changes on the array, where in one change you can replace **any** element in the array with **any** integer in the range from `0` to `k`.

You need to perform some changes (possibly none) such that the final array satisfies the following condition:

- There exists an integer `X` such that `abs(a[i] - a[n - i - 1]) = X` for all `(0 <= i < n)`.

Return the **minimum** number of changes required to satisfy the above condition.

**Example 1:**

**Input:** nums = \[1,0,1,2,4,3\], k = 4

**Output:** 2

**Explanation:**  
 We can perform the following changes:

- Replace `nums[1]` by 2. The resulting array is `nums = [1,2,1,2,4,3]`.
- Replace `nums[3]` by 3. The resulting array is `nums = [1,2,1,3,4,3]`.

The integer `X` will be 2.

**Example 2:**

**Input:** nums = \[0,1,2,3,3,6,5,4\], k = 6

**Output:** 2

**Explanation:**  
 We can perform the following operations:

- Replace `nums[3]` by 0. The resulting array is `nums = [0,1,2,0,3,6,5,4]`.
- Replace `nums[4]` by 4. The resulting array is `nums = [0,1,2,0,4,6,5,4]`.

The integer `X` will be 4.

**Constraints:**

- `2 <= n == nums.length <= 105`
- `n` is even.
- `0 <= nums[i] <= k <= 105`

## Hints

- There are at most `k + 1` possible values of the integer `X`.
- How do we calculate the minimum number of changes efficiently if we fix the value of `X` before applying any changes?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minChanges(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minChanges(vector<int>& nums, int k) {
        
    }
};
```
