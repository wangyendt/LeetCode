---
id: "2289"
slug: "steps-to-make-array-non-decreasing"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array","linked-list","dynamic-programming","monotonic-stack","simulation"]
ac_rate: 26.979815599302267
likes: 172
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/steps-to-make-array-non-decreasing/"
leetcode_com_url: "https://leetcode.com/problems/steps-to-make-array-non-decreasing/"
---

# 2289. 使数组按非递减顺序排列 / Steps to Make Array Non-decreasing

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 。在一步操作中，移除所有满足 `nums[i - 1] > nums[i]` 的 `nums[i]` ，其中 `0 < i < nums.length` 。

重复执行步骤，直到 `nums` 变为 **非递减** 数组，返回所需执行的操作数。

**示例 1：**

```
输入：nums = [5,3,4,4,7,3,6,11,8,5,11]
输出：3
解释：执行下述几个步骤：
- 步骤 1 ：[5,3,4,4,7,3,6,11,8,5,11] 变为 [5,4,4,7,6,11,11]
- 步骤 2 ：[5,4,4,7,6,11,11] 变为 [5,4,7,11,11]
- 步骤 3 ：[5,4,7,11,11] 变为 [5,7,11,11]
[5,7,11,11] 是一个非递减数组，因此，返回 3 。
```

**示例 2：**

```
输入：nums = [4,5,7,7,13]
输出：0
解释：nums 已经是一个非递减数组，因此，返回 0 。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given a **0-indexed** integer array `nums`. In one step, **remove** all elements `nums[i]` where `nums[i - 1] > nums[i]` for all `0 < i < nums.length`.

Return *the number of steps performed until* `nums` *becomes a **non-decreasing** array*.

**Example 1:**

```
Input: nums = [5,3,4,4,7,3,6,11,8,5,11]
Output: 3
Explanation: The following are the steps performed:
- Step 1: [5,3,4,4,7,3,6,11,8,5,11] becomes [5,4,4,7,6,11,11]
- Step 2: [5,4,4,7,6,11,11] becomes [5,4,7,11,11]
- Step 3: [5,4,7,11,11] becomes [5,7,11,11]
[5,7,11,11] is a non-decreasing array. Therefore, we return 3.
```

**Example 2:**

```
Input: nums = [4,5,7,7,13]
Output: 0
Explanation: nums is already a non-decreasing array. Therefore, we return 0.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Notice that an element will be removed if and only if there exists a strictly greater element to the left of it in the array.
- For each element, we need to find the number of rounds it will take for it to be removed. The answer is the maximum number of rounds for all elements. Build an array dp to hold this information where the answer is the maximum value of dp.
- Use a stack of the indices. While processing element nums\[i\], remove from the stack all the indices of elements that are smaller than nums\[i\]. dp\[i\] should be set to the maximum of dp\[i\] + 1 and dp\[removed index\].

## Similar Questions

- [删除一个元素使数组严格递增](https://leetcode.cn/problems/remove-one-element-to-make-the-array-strictly-increasing/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def totalSteps(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int totalSteps(vector<int>& nums) {
        
    }
};
```
