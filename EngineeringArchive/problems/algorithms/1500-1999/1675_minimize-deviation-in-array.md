---
id: "1675"
slug: "minimize-deviation-in-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","ordered-set","heap-priority-queue"]
ac_rate: 47.63657095470094
likes: 130
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimize-deviation-in-array/"
leetcode_com_url: "https://leetcode.com/problems/minimize-deviation-in-array/"
---

# 1675. 数组的最小偏移量 / Minimize Deviation in Array

## 中文题目

给你一个由 `n` 个正整数组成的数组 `nums` 。

你可以对数组的任意元素执行任意次数的两类操作：

- 如果元素是 **偶数** ，**除以** `2`

  - 例如，如果数组是 `[1,2,3,4]` ，那么你可以对最后一个元素执行此操作，使其变成 `[1,2,3,2]`
- 如果元素是 **奇数** ，**乘上** `2`

  - 例如，如果数组是 `[1,2,3,4]` ，那么你可以对第一个元素执行此操作，使其变成 `[2,2,3,4]`

数组的 **偏移量** 是数组中任意两个元素之间的 **最大差值** 。

返回数组在执行某些操作之后可以拥有的 **最小偏移量** 。

**示例 1：**

```
输入：nums = [1,2,3,4]
输出：1
解释：你可以将数组转换为 [1,2,3,2]，然后转换成 [2,2,3,2]，偏移量是 3 - 2 = 1
```

**示例 2：**

```
输入：nums = [4,1,5,20,3]
输出：3
解释：两次操作后，你可以将数组转换为 [4,2,5,5,3]，偏移量是 5 - 2 = 3
```

**示例 3：**

```
输入：nums = [2,10,8]
输出：3
```

**提示：**

- `n == nums.length`
- `2 <= n <= 5 * 104`
- `1 <= nums[i] <= 109`

## English Statement

You are given an array `nums` of `n` positive integers.

You can perform two types of operations on any element of the array any number of times:

- If the element is **even**, **divide** it by `2`.

  - For example, if the array is `[1,2,3,4]`, then you can do this operation on the last element, and the array will be `[1,2,3,2].`
- If the element is **odd**, **multiply** it by `2`.

  - For example, if the array is `[1,2,3,4]`, then you can do this operation on the first element, and the array will be `[2,2,3,4].`

The **deviation** of the array is the **maximum difference** between any two elements in the array.

Return *the **minimum deviation** the array can have after performing some number of operations.*

**Example 1:**

```
Input: nums = [1,2,3,4]
Output: 1
Explanation: You can transform the array to [1,2,3,2], then to [2,2,3,2], then the deviation will be 3 - 2 = 1.
```

**Example 2:**

```
Input: nums = [4,1,5,20,3]
Output: 3
Explanation: You can transform the array after two operations to [4,2,5,5,3], then the deviation will be 5 - 2 = 3.
```

**Example 3:**

```
Input: nums = [2,10,8]
Output: 3
```

**Constraints:**

- `n == nums.length`
- `2 <= n <= 5 * 104`
- `1 <= nums[i] <= 109`

## Hints

- Assume you start with the minimum possible value for each number so you can only multiply a number by 2 till it reaches its maximum possible value.
- If there is a better solution than the current one, then it must have either its maximum value less than the current maximum value, or the minimum value larger than the current minimum value.
- Since that we only increase numbers (multiply them by 2), we cannot decrease the current maximum value, so we must multiply the current minimum number by 2.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumDeviation(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumDeviation(vector<int>& nums) {
        
    }
};
```
