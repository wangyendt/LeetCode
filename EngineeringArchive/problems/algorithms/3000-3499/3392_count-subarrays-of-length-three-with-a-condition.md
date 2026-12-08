---
id: "3392"
slug: "count-subarrays-of-length-three-with-a-condition"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 68.4987153669884
likes: 31
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-subarrays-of-length-three-with-a-condition/"
leetcode_com_url: "https://leetcode.com/problems/count-subarrays-of-length-three-with-a-condition/"
---

# 3392. 统计符合条件长度为 3 的子数组数目 / Count Subarrays of Length Three With a Condition

## 中文题目

给你一个整数数组 `nums` ，请你返回长度为 3 的 子数组 的数量，满足第一个数和第三个数的和恰好为第二个数的一半。

**子数组** 指的是一个数组中连续 **非空** 的元素序列。

**示例 1：**

**输入：**nums = \[1,2,1,4,1\]

**输出：**1

**解释：**

只有子数组 `[1,4,1]` 包含 3 个元素且第一个和第三个数字之和是中间数字的一半。number.

**示例 2：**

**输入：**nums = \[1,1,1\]

**输出：**0

**解释：**

`[1,1,1]` 是唯一长度为 3 的子数组，但第一个数和第三个数的和不是第二个数的一半。

**提示：**

- `3 <= nums.length <= 100`
- `-100 <= nums[i] <= 100`

## English Statement

Given an integer array `nums`, return the number of subarrays of length 3 such that the sum of the first and third numbers equals *exactly* half of the second number.

**Example 1:**

**Input:** nums = \[1,2,1,4,1\]

**Output:** 1

**Explanation:**

Only the subarray `[1,4,1]` contains exactly 3 elements where the sum of the first and third numbers equals half the middle number.

**Example 2:**

**Input:** nums = \[1,1,1\]

**Output:** 0

**Explanation:**

`[1,1,1]` is the only subarray of length 3. However, its first and third numbers do not add to half the middle number.

**Constraints:**

- `3 <= nums.length <= 100`
- `-100 <= nums[i] <= 100`

## Hints

- The constraints are small. Consider checking every subarray.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countSubarrays(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countSubarrays(vector<int>& nums) {
        
    }
};
```
