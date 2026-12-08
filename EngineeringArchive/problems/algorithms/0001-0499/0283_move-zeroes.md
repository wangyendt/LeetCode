---
id: "283"
slug: "move-zeroes"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","two-pointers"]
ac_rate: 63.68517065058593
likes: 3029
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/move-zeroes/"
leetcode_com_url: "https://leetcode.com/problems/move-zeroes/"
---

# 283. 移动零 / Move Zeroes

## 中文题目

给定一个数组 `nums`，编写一个函数将所有 `0` 移动到数组的末尾，同时保持非零元素的相对顺序。

**请注意** ，必须在不复制数组的情况下原地对数组进行操作。

**示例 1:**

```
输入: nums = [0,1,0,3,12]
输出: [1,3,12,0,0]
```

**示例 2:**

```
输入: nums = [0]
输出: [0]
```

**提示**:

- `1 <= nums.length <= 104`
- `-231 <= nums[i] <= 231 - 1`

**进阶：**你能尽量减少完成的操作次数吗？

## English Statement

Given an integer array `nums`, move all `0`'s to the end of it while maintaining the relative order of the non-zero elements.

**Note** that you must do this in-place without making a copy of the array.

**Example 1:**

```
Input: nums = [0,1,0,3,12]
Output: [1,3,12,0,0]
```

**Example 2:**

```
Input: nums = [0]
Output: [0]
```

**Constraints:**

- `1 <= nums.length <= 104`
- `-231 <= nums[i] <= 231 - 1`

**Follow up:** Could you minimize the total number of operations done?

## Hints

- **In-place** means we should not be allocating any space for extra array. But we are allowed to modify the existing array. However, as a first step, try coming up with a solution that makes use of additional space. For this problem as well, first apply the idea discussed using an additional array and the in-place solution will pop up eventually.
- A **two-pointer** approach could be helpful here. The idea would be to have one pointer for iterating the array and another pointer that just works on the non-zero elements of the array.

## Similar Questions

- [移除元素](https://leetcode.cn/problems/remove-element/) (Easy)
- [对数组执行操作](https://leetcode.cn/problems/apply-operations-to-an-array/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    void moveZeroes(vector<int>& nums) {
        
    }
};
```
