---
id: "2855"
slug: "minimum-right-shifts-to-sort-the-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 60.328742780986225
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-right-shifts-to-sort-the-array/"
leetcode_com_url: "https://leetcode.com/problems/minimum-right-shifts-to-sort-the-array/"
---

# 2855. 使数组成为递增数组的最少右移次数 / Minimum Right Shifts to Sort the Array

## 中文题目

给你一个长度为 `n` 下标从 **0** 开始的数组 `nums` ，数组中的元素为 **互不相同** 的正整数。请你返回让 `nums` 成为递增数组的 **最少右移** 次数，如果无法得到递增数组，返回 `-1` 。

一次 **右移** 指的是同时对所有下标进行操作，将下标为 `i` 的元素移动到下标 `(i + 1) % n` 处。

**示例 1：**

```
输入：nums = [3,4,5,1,2]
输出：2
解释：
第一次右移后，nums = [2,3,4,5,1] 。
第二次右移后，nums = [1,2,3,4,5] 。
现在 nums 是递增数组了，所以答案为 2 。
```

**示例 2：**

```
输入：nums = [1,3,5]
输出：0
解释：nums 已经是递增数组了，所以答案为 0 。
```

**示例 3：**

```
输入：nums = [2,1,4]
输出：-1
解释：无法将数组变为递增数组。
```

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
- `nums` 中的整数互不相同。

## English Statement

You are given a **0-indexed** array `nums` of length `n` containing **distinct** positive integers. Return *the **minimum** number of **right shifts** required to sort* `nums` *and* `-1` *if this is not possible.*

A **right shift** is defined as shifting the element at index `i` to index `(i + 1) % n`, for all indices.

**Example 1:**

```
Input: nums = [3,4,5,1,2]
Output: 2
Explanation: 
After the first right shift, nums = [2,3,4,5,1].
After the second right shift, nums = [1,2,3,4,5].
Now nums is sorted; therefore the answer is 2.
```

**Example 2:**

```
Input: nums = [1,3,5]
Output: 0
Explanation: nums is already sorted therefore, the answer is 0.
```

**Example 3:**

```
Input: nums = [2,1,4]
Output: -1
Explanation: It's impossible to sort the array using right shifts.
```

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
- `nums` contains distinct integers.

## Hints

- Find the pivot point around which the array is rotated.
- Will the answer exist if there is more than one point where `nums[i] < nums[i-1]`?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumRightShifts(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumRightShifts(vector<int>& nums) {
        
    }
};
```
