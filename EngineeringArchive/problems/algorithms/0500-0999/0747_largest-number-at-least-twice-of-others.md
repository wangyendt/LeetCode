---
id: "747"
slug: "largest-number-at-least-twice-of-others"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","sorting"]
ac_rate: 47.81300117379471
likes: 219
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/largest-number-at-least-twice-of-others/"
leetcode_com_url: "https://leetcode.com/problems/largest-number-at-least-twice-of-others/"
---

# 747. 至少是其他数字两倍的最大数 / Largest Number At Least Twice of Others

## 中文题目

给你一个整数数组 `nums` ，其中总是存在 **唯一的** 一个最大整数 。

请你找出数组中的最大元素并检查它是否 **至少是数组中每个其他数字的两倍** 。如果是，则返回 **最大元素的下标** ，否则返回 `-1` 。

**示例 1：**

```
输入：nums = [3,6,1,0]
输出：1
解释：6 是最大的整数，对于数组中的其他整数，6 至少是数组中其他元素的两倍。6 的下标是 1 ，所以返回 1 。
```

**示例 2：**

```
输入：nums = [1,2,3,4]
输出：-1
解释：4 没有超过 3 的两倍大，所以返回 -1 。
```

**提示：**

- `2 <= nums.length <= 50`
- `0 <= nums[i] <= 100`
- `nums` 中的最大元素是唯一的

## English Statement

You are given an integer array `nums` where the largest integer is **unique**.

Determine whether the largest element in the array is **at least twice** as much as every other number in the array. If it is, return *the **index** of the largest element, or return* `-1` *otherwise*.

**Example 1:**

```
Input: nums = [3,6,1,0]
Output: 1
Explanation: 6 is the largest integer.
For every other number in the array x, 6 is at least twice as big as x.
The index of value 6 is 1, so we return 1.
```

**Example 2:**

```
Input: nums = [1,2,3,4]
Output: -1
Explanation: 4 is less than twice the value of 3, so we return -1.
```

**Constraints:**

- `2 <= nums.length <= 50`
- `0 <= nums[i] <= 100`
- The largest element in `nums` is unique.

## Hints

- Scan through the array to find the unique largest element \`m\`, keeping track of it's index \`maxIndex\`. Scan through the array again. If we find some \`x != m\` with \`m < 2\*x\`, we should return \`-1\`. Otherwise, we should return \`maxIndex\`.

## Similar Questions

- [将找到的值乘以 2](https://leetcode.cn/problems/keep-multiplying-found-values-by-two/) (Easy)
- [按奇偶性交换后的最大数字](https://leetcode.cn/problems/largest-number-after-digit-swaps-by-parity/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int dominantIndex(vector<int>& nums) {
        
    }
};
```
