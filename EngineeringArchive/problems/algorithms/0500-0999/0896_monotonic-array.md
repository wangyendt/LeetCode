---
id: "896"
slug: "monotonic-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 55.75225839475021
likes: 248
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/monotonic-array/"
leetcode_com_url: "https://leetcode.com/problems/monotonic-array/"
---

# 896. 单调数列 / Monotonic Array

## 中文题目

如果数组是单调递增或单调递减的，那么它是 **单调** *的*。

如果对于所有 `i <= j`，`nums[i] <= nums[j]`，那么数组 `nums` 是单调递增的。 如果对于所有 `i <= j`，`nums[i] >= nums[j]`，那么数组 `nums` 是单调递减的。

当给定的数组 `nums` 是单调数组时返回 `true`，否则返回 `false`。

**示例 1：**

```
输入：nums = [1,2,2,3]
输出：true
```

**示例 2：**

```
输入：nums = [6,5,4,4]
输出：true
```

**示例 3：**

```
输入：nums = [1,3,2]
输出：false
```

**提示：**

- `1 <= nums.length <= 105`
- `-105 <= nums[i] <= 105`

## English Statement

An array is **monotonic** if it is either monotone increasing or monotone decreasing.

An array `nums` is monotone increasing if for all `i <= j`, `nums[i] <= nums[j]`. An array `nums` is monotone decreasing if for all `i <= j`, `nums[i] >= nums[j]`.

Given an integer array `nums`, return `true` *if the given array is monotonic, or* `false` *otherwise*.

**Example 1:**

```
Input: nums = [1,2,2,3]
Output: true
```

**Example 2:**

```
Input: nums = [6,5,4,4]
Output: true
```

**Example 3:**

```
Input: nums = [1,3,2]
Output: false
```

**Constraints:**

- `1 <= nums.length <= 105`
- `-105 <= nums[i] <= 105`

## Hints

_No hints available._

## Similar Questions

- [统计数组中峰和谷的数量](https://leetcode.cn/problems/count-hills-and-valleys-in-an-array/) (Easy)
- [单调数组对的数目 I](https://leetcode.cn/problems/find-the-count-of-monotonic-pairs-i/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isMonotonic(vector<int>& nums) {
        
    }
};
```
