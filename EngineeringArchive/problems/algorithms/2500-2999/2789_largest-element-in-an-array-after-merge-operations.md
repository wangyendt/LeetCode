---
id: "2789"
slug: "largest-element-in-an-array-after-merge-operations"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array"]
ac_rate: 57.65111870777506
likes: 96
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/largest-element-in-an-array-after-merge-operations/"
leetcode_com_url: "https://leetcode.com/problems/largest-element-in-an-array-after-merge-operations/"
---

# 2789. 合并后数组中的最大元素 / Largest Element in an Array after Merge Operations

## 中文题目

给你一个下标从 **0** 开始、由正整数组成的数组 `nums` 。

你可以在数组上执行下述操作 **任意** 次：

- 选中一个同时满足 `0 <= i < nums.length - 1` 和 `nums[i] <= nums[i + 1]` 的下标 `i` 。将元素 `nums[i + 1]` 替换为 `nums[i] + nums[i + 1]` ，并从数组中删除元素 `nums[i]` 。

返回你可以从最终数组中获得的 **最大** 元素的值。

**示例 1：**

```
输入：nums = [2,3,7,9,3]
输出：21
解释：我们可以在数组上执行下述操作：
- 选中 i = 0 ，得到数组 nums = [5,7,9,3] 。
- 选中 i = 1 ，得到数组 nums = [5,16,3] 。
- 选中 i = 0 ，得到数组 nums = [21,3] 。
最终数组中的最大元素是 21 。可以证明我们无法获得更大的元素。
```

**示例 2：**

```
输入：nums = [5,3,3]
输出：11
解释：我们可以在数组上执行下述操作：
- 选中 i = 1 ，得到数组 nums = [5,6] 。
- 选中 i = 0 ，得到数组 nums = [11] 。
最终数组中只有一个元素，即 11 。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## English Statement

You are given a **0-indexed** array `nums` consisting of positive integers.

You can do the following operation on the array **any** number of times:

- Choose an index `i` such that `0 <= i < nums.length - 1` and `nums[i] <= nums[i + 1]`. Replace the element `nums[i + 1]` with `nums[i] + nums[i + 1]` and delete the element `nums[i]` from the array.

Return *the value of the **largest** element that you can possibly obtain in the final array.*

**Example 1:**

```
Input: nums = [2,3,7,9,3]
Output: 21
Explanation: We can apply the following operations on the array:
- Choose i = 0. The resulting array will be nums = [5,7,9,3].
- Choose i = 1. The resulting array will be nums = [5,16,3].
- Choose i = 0. The resulting array will be nums = [21,3].
The largest element in the final array is 21. It can be shown that we cannot obtain a larger element.
```

**Example 2:**

```
Input: nums = [5,3,3]
Output: 11
Explanation: We can do the following operations on the array:
- Choose i = 1. The resulting array will be nums = [5,6].
- Choose i = 0. The resulting array will be nums = [11].
There is only one element in the final array, which is 11.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## Hints

- Start from the end of the array and keep merging elements together until it is no longer possible.
- The answer will be the resulting element from the last merge operation.

## Similar Questions

- [跳跃游戏](https://leetcode.cn/problems/jump-game/) (Medium)
- [打家劫舍](https://leetcode.cn/problems/house-robber/) (Medium)
- [获取生成数组中的最大值](https://leetcode.cn/problems/get-maximum-in-generated-array/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maxArrayValue(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxArrayValue(vector<int>& nums) {
        
    }
};
```
