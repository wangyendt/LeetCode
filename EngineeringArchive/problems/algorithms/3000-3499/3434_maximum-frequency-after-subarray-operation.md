---
id: "3434"
slug: "maximum-frequency-after-subarray-operation"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","dynamic-programming","enumeration","prefix-sum"]
ac_rate: 43.63256784968685
likes: 15
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-frequency-after-subarray-operation/"
leetcode_com_url: "https://leetcode.com/problems/maximum-frequency-after-subarray-operation/"
---

# 3434. 子数组操作后的最大频率 / Maximum Frequency After Subarray Operation

## 中文题目

给你一个长度为 `n` 的数组 `nums` ，同时给你一个整数 `k` 。

你可以对 `nums` 执行以下操作 **一次** ：

- 选择一个子数组 `nums[i..j]` ，其中 `0 <= i <= j <= n - 1` 。
- 选择一个整数 `x` 并将 `nums[i..j]` 中 **所有** 元素都增加 `x` 。

请你返回执行以上操作以后数组中 `k` 出现的 **最大** 频率。

**子数组** 是一个数组中一段连续 **非空** 的元素序列。

**示例 1：**

**输入：**nums = \[1,2,3,4,5,6\], k = 1

**输出：**2

**解释：**

将 `nums[2..5]` 增加 -5 后，1 在数组 `[1, 2, -2, -1, 0, 1]` 中的频率为最大值 2 。

**示例 2：**

**输入：**nums = \[10,2,3,4,5,5,4,3,2,2\], k = 10

**输出：**4

**解释：**

将 `nums[1..9]` 增加 8 以后，10 在数组 `[10, 10, 11, 12, 13, 13, 12, 11, 10, 10]` 中的频率为最大值 4 。

**提示：**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 50`
- `1 <= k <= 50`

## English Statement

You are given an array `nums` of length `n`. You are also given an integer `k`.

You perform the following operation on `nums` **once**:

- Select a subarray `nums[i..j]` where `0 <= i <= j <= n - 1`.
- Select an integer `x` and add `x` to **all** the elements in `nums[i..j]`.

Find the **maximum** frequency of the value `k` after the operation.

**Example 1:**

**Input:** nums = \[1,2,3,4,5,6\], k = 1

**Output:** 2

**Explanation:**

After adding -5 to `nums[2..5]`, 1 has a frequency of 2 in `[1, 2, -2, -1, 0, 1]`.

**Example 2:**

**Input:** nums = \[10,2,3,4,5,5,4,3,2,2\], k = 10

**Output:** 4

**Explanation:**

After adding 8 to `nums[1..9]`, 10 has a frequency of 4 in `[10, 10, 11, 12, 13, 13, 12, 11, 10, 10]`.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 50`
- `1 <= k <= 50`

## Hints

- Fix the element you want to convert to `k`.
- Use prefix sums to optimize counting occurrences of an element.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxFrequency(vector<int>& nums, int k) {
        
    }
};
```
