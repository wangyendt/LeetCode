---
id: "2733"
slug: "neither-minimum-nor-maximum"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","sorting"]
ac_rate: 78.16300358201035
likes: 18
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/neither-minimum-nor-maximum/"
leetcode_com_url: "https://leetcode.com/problems/neither-minimum-nor-maximum/"
---

# 2733. 既不是最小值也不是最大值 / Neither Minimum nor Maximum

## 中文题目

给你一个整数数组 `nums` ，数组由 **不同正整数** 组成，请你找出并返回数组中 **任一** 既不是 **最小值** 也不是 **最大值** 的数字，如果不存在这样的数字，返回 **`-1`** 。

返回所选整数。

**示例 1：**

```
输入：nums = [3,2,1,4]
输出：2
解释：在这个示例中，最小值是 1 ，最大值是 4 。因此，2 或 3 都是有效答案。
```

**示例 2：**

```
输入：nums = [1,2]
输出：-1
解释：由于不存在既不是最大值也不是最小值的数字，我们无法选出满足题目给定条件的数字。因此，不存在答案，返回 -1 。
```

**示例 3：**

```
输入：nums = [2,1,3]
输出：2
解释：2 既不是最小值，也不是最大值，这个示例只有这一个有效答案。 
```

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
- `nums` 中的所有数字互不相同

## English Statement

Given an integer array `nums` containing **distinct** **positive** integers, find and return **any** number from the array that is neither the **minimum** nor the **maximum** value in the array, or **`-1`** if there is no such number.

Return *the selected integer.*

**Example 1:**

```
Input: nums = [3,2,1,4]
Output: 2
Explanation: In this example, the minimum value is 1 and the maximum value is 4. Therefore, either 2 or 3 can be valid answers.
```

**Example 2:**

```
Input: nums = [1,2]
Output: -1
Explanation: Since there is no number in nums that is neither the maximum nor the minimum, we cannot select a number that satisfies the given condition. Therefore, there is no answer.
```

**Example 3:**

```
Input: nums = [2,1,3]
Output: 2
Explanation: Since 2 is neither the maximum nor the minimum value in nums, it is the only valid answer. 
```

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
- All values in `nums` are distinct

## Hints

- Find any value in the array that is not the minimum or the maximum value.

## Similar Questions

- [第三大的数](https://leetcode.cn/problems/third-maximum-number/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findNonMinOrMax(vector<int>& nums) {
        
    }
};
```
