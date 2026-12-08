---
id: "3347"
slug: "maximum-frequency-of-an-element-after-performing-operations-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","binary-search","prefix-sum","sorting","sliding-window"]
ac_rate: 58.13467896293719
likes: 28
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-frequency-of-an-element-after-performing-operations-ii/"
leetcode_com_url: "https://leetcode.com/problems/maximum-frequency-of-an-element-after-performing-operations-ii/"
---

# 3347. 执行操作后元素的最高频率 II / Maximum Frequency of an Element After Performing Operations II

## 中文题目

给你一个整数数组 `nums` 和两个整数 `k` 和 `numOperations` 。

你必须对 `nums` 执行 **操作** `numOperations` 次。每次操作中，你可以：

- 选择一个下标 `i` ，它在之前的操作中 **没有** 被选择过。
- 将 `nums[i]` 增加范围 `[-k, k]` 中的一个整数。

在执行完所有操作以后，请你返回 `nums` 中出现 **频率最高** 元素的出现次数。

一个元素 `x` 的 **频率** 指的是它在数组中出现的次数。

**示例 1：**

**输入：**nums = \[1,4,5\], k = 1, numOperations = 2

**输出：**2

**解释：**

通过以下操作得到最高频率 2 ：

- 将 `nums[1]` 增加 0 ，`nums` 变为 `[1, 4, 5]` 。
- 将 `nums[2]` 增加 -1 ，`nums` 变为 `[1, 4, 4]` 。

**示例 2：**

**输入：**nums = \[5,11,20,20\], k = 5, numOperations = 1

**输出：**2

**解释：**

通过以下操作得到最高频率 2 ：

- 将 `nums[1]` 增加 0 。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `0 <= k <= 109`
- `0 <= numOperations <= nums.length`

## English Statement

You are given an integer array `nums` and two integers `k` and `numOperations`.

You must perform an **operation** `numOperations` times on `nums`, where in each operation you:

- Select an index `i` that was **not** selected in any previous operations.
- Add an integer in the range `[-k, k]` to `nums[i]`.

Return the **maximum** possible frequency of any element in `nums` after performing the **operations**.

**Example 1:**

**Input:** nums = \[1,4,5\], k = 1, numOperations = 2

**Output:** 2

**Explanation:**

We can achieve a maximum frequency of two by:

- Adding 0 to `nums[1]`, after which `nums` becomes `[1, 4, 5]`.
- Adding -1 to `nums[2]`, after which `nums` becomes `[1, 4, 4]`.

**Example 2:**

**Input:** nums = \[5,11,20,20\], k = 5, numOperations = 1

**Output:** 2

**Explanation:**

We can achieve a maximum frequency of two by:

- Adding 0 to `nums[1]`.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `0 <= k <= 109`
- `0 <= numOperations <= nums.length`

## Hints

- The optimal values to check are `nums[i] - k`, `nums[i]`, and `nums[i] + k`.

## Similar Questions

- [最高频元素的频数](https://leetcode.cn/problems/frequency-of-the-most-frequent-element/) (Medium)
- [最大频率元素计数](https://leetcode.cn/problems/count-elements-with-maximum-frequency/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maxFrequency(self, nums: List[int], k: int, numOperations: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxFrequency(vector<int>& nums, int k, int numOperations) {
        
    }
};
```
