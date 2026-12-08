---
id: "16"
slug: "3sum-closest"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","sorting"]
ac_rate: 44.92887351497918
likes: 1833
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/3sum-closest/"
leetcode_com_url: "https://leetcode.com/problems/3sum-closest/"
---

# 16. 最接近的三数之和 / 3Sum Closest

## 中文题目

给定一个长度为 `n` 的整数数组 `nums` 和 一个整数 `target`。

请你从 `nums` 中选出三个在 **不同下标位置** 的整数，使它们的和与 `target` **最接近**。

返回这三个数的和。

假定每组输入只存在 **恰好** 一个解。

**示例 1：**

```
输入：nums = [-1,2,1,-4], target = 1
输出：2
解释：与 target 最接近的和是 2 (-1 + 2 + 1 = 2)。
```

**示例 2：**

```
输入：nums = [0,0,0], target = 1
输出：0
解释：与 target 最接近的和是 0（0 + 0 + 0 = 0）。
```

**提示：**

- `3 <= nums.length <= 1000`
- `-1000 <= nums[i] <= 1000`
- `-104 <= target <= 104`

## English Statement

You are given an integer array `nums` of length `n` and an integer `target`.

Find three integers at **distinct indices** in `nums` such that the sum is **closest** to `target`.

Return the sum of the three integers.

You may assume that each input would have **exactly** one solution.

**Example 1:**

```
Input: nums = [-1,2,1,-4], target = 1
Output: 2
Explanation: The sum that is closest to the target is 2. (-1 + 2 + 1 = 2).
```

**Example 2:**

```
Input: nums = [0,0,0], target = 1
Output: 0
Explanation: The sum that is closest to the target is 0. (0 + 0 + 0 = 0).
```

**Constraints:**

- `3 <= nums.length <= 500`
- `-1000 <= nums[i] <= 1000`
- `-104 <= target <= 104`

## Hints

_No hints available._

## Similar Questions

- [三数之和](https://leetcode.cn/problems/3sum/) (Medium)
- [较小的三数之和](https://leetcode.cn/problems/3sum-smaller/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int threeSumClosest(vector<int>& nums, int target) {
        
    }
};
```
