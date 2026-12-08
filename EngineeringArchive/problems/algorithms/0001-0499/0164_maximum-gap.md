---
id: "164"
slug: "maximum-gap"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","bucket-sort","radix-sort","sorting","pigeonhole-principle"]
ac_rate: 59.388411477963714
likes: 669
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-gap/"
leetcode_com_url: "https://leetcode.com/problems/maximum-gap/"
---

# 164. 最大间距 / Maximum Gap

## 中文题目

给定一个无序的数组 `nums`，返回 *数组在排序之后，相邻元素之间最大的差值* 。如果数组元素个数小于 2，则返回 `0` 。

您必须编写一个在「线性时间」内运行并使用「线性额外空间」的算法。

**示例 1:**

```
输入: nums = [3,6,9,1]
输出: 3
解释: 排序后的数组是 [1,3,6,9], 其中相邻元素 (3,6) 和 (6,9) 之间都存在最大差值 3。
```

**示例 2:**

```
输入: nums = [10]
输出: 0
解释: 数组元素个数小于 2，因此返回 0。
```

**提示:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## English Statement

Given an integer array `nums`, return *the maximum difference between two successive elements in its sorted form*. If the array contains less than two elements, return `0`.

You must write an algorithm that runs in linear time and uses linear extra space.

**Example 1:**

```
Input: nums = [3,6,9,1]
Output: 3
Explanation: The sorted form of the array is [1,3,6,9], either (3,6) or (6,9) has the maximum difference 3.
```

**Example 2:**

```
Input: nums = [10]
Output: 0
Explanation: The array contains less than 2 elements, therefore return 0.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## Hints

_No hints available._

## Similar Questions

- [两点之间不包含任何点的最宽垂直区域](https://leetcode.cn/problems/widest-vertical-area-between-two-points-containing-no-points/) (Easy)
- [不含特殊楼层的最大连续楼层数](https://leetcode.cn/problems/maximum-consecutive-floors-without-special-floors/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumGap(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumGap(vector<int>& nums) {
        
    }
};
```
