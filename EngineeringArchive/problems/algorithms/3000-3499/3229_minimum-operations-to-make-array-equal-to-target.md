---
id: "3229"
slug: "minimum-operations-to-make-array-equal-to-target"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","greedy","array","dynamic-programming","monotonic-stack"]
ac_rate: 36.147095695779356
likes: 22
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-array-equal-to-target/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-array-equal-to-target/"
---

# 3229. 使数组等于目标数组所需的最少操作次数 / Minimum Operations to Make Array Equal to Target

## 中文题目

给你两个长度相同的正整数数组 `nums` 和 `target`。

在一次操作中，你可以选择 `nums` 的任何子数组，并将该子数组内的每个元素的值增加或减少 1。

返回使 `nums` 数组变为 `target` 数组所需的 **最少** 操作次数。

**示例 1：**

**输入：** nums = \[3,5,1,2\], target = \[4,6,2,4\]

**输出：** 2

**解释：**

执行以下操作可以使 `nums` 等于 `target`：  
 - `nums[0..3]` 增加 1，`nums = [4,6,2,3]`。  
 - `nums[3..3]` 增加 1，`nums = [4,6,2,4]`。

**示例 2：**

**输入：** nums = \[1,3,2\], target = \[2,1,4\]

**输出：** 5

**解释：**

执行以下操作可以使 `nums` 等于 `target`：  
 - `nums[0..0]` 增加 1，`nums = [2,3,2]`。  
 - `nums[1..1]` 减少 1，`nums = [2,2,2]`。  
 - `nums[1..1]` 减少 1，`nums = [2,1,2]`。  
 - `nums[2..2]` 增加 1，`nums = [2,1,3]`。  
 - `nums[2..2]` 增加 1，`nums = [2,1,4]`。

**提示：**

- `1 <= nums.length == target.length <= 105`
- `1 <= nums[i], target[i] <= 108`

## English Statement

You are given two positive integer arrays `nums` and `target`, of the same length.

In a single operation, you can select any subarray of `nums` and increment each element within that subarray by 1 or decrement each element within that subarray by 1.

Return the **minimum** number of operations required to make `nums` equal to the array `target`.

**Example 1:**

**Input:** nums = \[3,5,1,2\], target = \[4,6,2,4\]

**Output:** 2

**Explanation:**

We will perform the following operations to make `nums` equal to `target`:  
 - Increment `nums[0..3]` by 1, `nums = [4,6,2,3]`.  
 - Increment `nums[3..3]` by 1, `nums = [4,6,2,4]`.

**Example 2:**

**Input:** nums = \[1,3,2\], target = \[2,1,4\]

**Output:** 5

**Explanation:**

We will perform the following operations to make `nums` equal to `target`:  
 - Increment `nums[0..0]` by 1, `nums = [2,3,2]`.  
 - Decrement `nums[1..1]` by 1, `nums = [2,2,2]`.  
 - Decrement `nums[1..1]` by 1, `nums = [2,1,2]`.  
 - Increment `nums[2..2]` by 1, `nums = [2,1,3]`.  
 - Increment `nums[2..2]` by 1, `nums = [2,1,4]`.

**Constraints:**

- `1 <= nums.length == target.length <= 105`
- `1 <= nums[i], target[i] <= 108`

## Hints

- Change `nums'[i] = nums[i] - target[i]`, so our goal is to make `nums'` into all 0s.
- Divide and conquer.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumOperations(self, nums: List[int], target: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minimumOperations(vector<int>& nums, vector<int>& target) {
        
    }
};
```
