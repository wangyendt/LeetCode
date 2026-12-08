---
id: "2009"
slug: "minimum-number-of-operations-to-make-array-continuous"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","binary-search","sliding-window"]
ac_rate: 51.785352226903065
likes: 110
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-operations-to-make-array-continuous/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-operations-to-make-array-continuous/"
---

# 2009. 使数组连续的最少操作数 / Minimum Number of Operations to Make Array Continuous

## 中文题目

给你一个整数数组 `nums` 。每一次操作中，你可以将 `nums` 中 **任意** 一个元素替换成 **任意** 整数。

如果 `nums` 满足以下条件，那么它是 **连续的** ：

- `nums` 中所有元素都是 **互不相同** 的。
- `nums` 中 **最大** 元素与 **最小** 元素的差等于 `nums.length - 1` 。

比方说，`nums = [4, 2, 5, 3]` 是 **连续的** ，但是 `nums = [1, 2, 3, 5, 6]` **不是连续的** 。

请你返回使 `nums` **连续** 的 **最少** 操作次数。

**示例 1：**

```
输入：nums = [4,2,5,3]
输出：0
解释：nums 已经是连续的了。
```

**示例 2：**

```
输入：nums = [1,2,3,5,6]
输出：1
解释：一个可能的解是将最后一个元素变为 4 。
结果数组为 [1,2,3,5,4] ，是连续数组。
```

**示例 3：**

```
输入：nums = [1,10,100,1000]
输出：3
解释：一个可能的解是：
- 将第二个元素变为 2 。
- 将第三个元素变为 3 。
- 将第四个元素变为 4 。
结果数组为 [1,2,3,4] ，是连续数组。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`. In one operation, you can replace **any** element in `nums` with **any** integer.

`nums` is considered **continuous** if both of the following conditions are fulfilled:

- All elements in `nums` are **unique**.
- The difference between the **maximum** element and the **minimum** element in `nums` equals `nums.length - 1`.

For example, `nums = [4, 2, 5, 3]` is **continuous**, but `nums = [1, 2, 3, 5, 6]` is **not continuous**.

Return the **minimum** number of operations to make `nums` **continuous**.

**Example 1:**

```
Input: nums = [4,2,5,3]
Output: 0
Explanation: nums is already continuous.
```

**Example 2:**

```
Input: nums = [1,2,3,5,6]
Output: 1
Explanation: One possible solution is to change the last element to 4.
The resulting array is [1,2,3,5,4], which is continuous.
```

**Example 3:**

```
Input: nums = [1,10,100,1000]
Output: 3
Explanation: One possible solution is to:
- Change the second element to 2.
- Change the third element to 3.
- Change the fourth element to 4.
The resulting array is [1,2,3,4], which is continuous.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Sort the array.
- For every index do a binary search to get the possible right end of the window and calculate the possible answer.

## Similar Questions

- [替换后的最长重复字符](https://leetcode.cn/problems/longest-repeating-character-replacement/) (Medium)
- [连续的子数组和](https://leetcode.cn/problems/continuous-subarray-sum/) (Medium)
- [移动石子直到连续 II](https://leetcode.cn/problems/moving-stones-until-consecutive-ii/) (Medium)
- [使整数变为 0 的最少操作次数](https://leetcode.cn/problems/minimum-one-bit-operations-to-make-integers-zero/) (Hard)
- [得到连续 K 个 1 的最少相邻交换次数](https://leetcode.cn/problems/minimum-adjacent-swaps-for-k-consecutive-ones/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums) {
        
    }
};
```
