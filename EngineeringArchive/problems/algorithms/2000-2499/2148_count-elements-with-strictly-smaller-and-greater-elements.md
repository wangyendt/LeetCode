---
id: "2148"
slug: "count-elements-with-strictly-smaller-and-greater-elements"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","counting","sorting"]
ac_rate: 57.53136382031566
likes: 35
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-elements-with-strictly-smaller-and-greater-elements/"
leetcode_com_url: "https://leetcode.com/problems/count-elements-with-strictly-smaller-and-greater-elements/"
---

# 2148. 元素计数 / Count Elements With Strictly Smaller and Greater Elements 

## 中文题目

给你一个整数数组 `nums` ，统计并返回在 `nums` 中同时至少具有一个严格较小元素和一个严格较大元素的元素数目。

**示例 1：**

```
输入：nums = [11,7,2,15]
输出：2
解释：元素 7 ：严格较小元素是元素 2 ，严格较大元素是元素 11 。
元素 11 ：严格较小元素是元素 7 ，严格较大元素是元素 15 。
总计有 2 个元素都满足在 nums 中同时存在一个严格较小元素和一个严格较大元素。
```

**示例 2：**

```
输入：nums = [-3,3,3,90]
输出：2
解释：元素 3 ：严格较小元素是元素 -3 ，严格较大元素是元素 90 。
由于有两个元素的值为 3 ，总计有 2 个元素都满足在 nums 中同时存在一个严格较小元素和一个严格较大元素。
```

**提示：**

- `1 <= nums.length <= 100`
- `-105 <= nums[i] <= 105`

## English Statement

Given an integer array `nums`, return *the number of elements that have **both** a strictly smaller and a strictly greater element appear in* `nums`.

**Example 1:**

```
Input: nums = [11,7,2,15]
Output: 2
Explanation: The element 7 has the element 2 strictly smaller than it and the element 11 strictly greater than it.
Element 11 has element 7 strictly smaller than it and element 15 strictly greater than it.
In total there are 2 elements having both a strictly smaller and a strictly greater element appear in nums.
```

**Example 2:**

```
Input: nums = [-3,3,3,90]
Output: 2
Explanation: The element 3 has the element -3 strictly smaller than it and the element 90 strictly greater than it.
Since there are two elements with the value 3, in total there are 2 elements having both a strictly smaller and a strictly greater element appear in nums.
```

**Constraints:**

- `1 <= nums.length <= 100`
- `-105 <= nums[i] <= 105`

## Hints

- All the elements in the array should be counted except for the minimum and maximum elements.
- If the array has n elements, the answer will be n - count(min(nums)) - count(max(nums))
- This formula will not work in case the array has all the elements equal, why?

## Similar Questions

- [寻找比目标字母大的最小字母](https://leetcode.cn/problems/find-smallest-letter-greater-than-target/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countElements(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countElements(vector<int>& nums) {
        
    }
};
```
