---
id: "3804"
slug: "number-of-centered-subarrays"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","enumeration"]
ac_rate: 69.96309963099631
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-centered-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/number-of-centered-subarrays/"
---

# 3804. 中心子数组的数量 / Number of Centered Subarrays

## 中文题目

给你一个整数数组 `nums`。

如果一个 **子数组** 的元素之和 **等于** 该子数组中的 **至少一个元素**，则该子数组被称为 **中心子数组**。

返回数组 `nums` 中 **中心子数组** 的数量。

**子数组** 是数组中的一个连续、非空元素序列。

**示例 1：**

**输入:** nums = \[-1,1,0\]

**输出:** 5

**解释:**

- 所有单元素子数组（`[-1]`，`[1]`，`[0]`）都是中心子数组。
- 子数组 `[1, 0]` 的元素之和为 1，且 1 存在于该子数组中。
- 子数组 `[-1, 1, 0]` 的元素之和为 0，且 0 存在于该子数组中。
- 因此，答案是 5。

**示例 2：**

**输入:** nums = \[2,-3\]

**输出:** 2

**解释:**

只有单元素子数组（`[2]`，`[-3]`）是中心子数组。

**提示：**

- `1 <= nums.length <= 500`
- `-105 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

A **subarray** of `nums` is called **centered** if the sum of its elements is **equal to at least one** element within that **same subarray**.

Return the number of **centered subarrays** of `nums`.

**Example 1:**

**Input:** nums = \[-1,1,0\]

**Output:** 5

**Explanation:**

- All single-element subarrays (`[-1]`, `[1]`, `[0]`) are centered.
- The subarray `[1, 0]` has a sum of 1, which is present in the subarray.
- The subarray `[-1, 1, 0]` has a sum of 0, which is present in the subarray.
- Thus, the answer is 5.

**Example 2:**

**Input:** nums = \[2,-3\]

**Output:** 2

**Explanation:**

Only single-element subarrays (`[2]`, `[-3]`) are centered.

**Constraints:**

- `1 <= nums.length <= 500`
- `-105 <= nums[i] <= 105`

## Hints

- Generate all subarrays and use a hashmap to check whether the sum exists in the generated subarrays.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def centeredSubarrays(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int centeredSubarrays(vector<int>& nums) {
        
    }
};
```
