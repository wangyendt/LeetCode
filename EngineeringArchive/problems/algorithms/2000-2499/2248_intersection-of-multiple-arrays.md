---
id: "2248"
slug: "intersection-of-multiple-arrays"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","counting","sorting"]
ac_rate: 67.02654071075123
likes: 42
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/intersection-of-multiple-arrays/"
leetcode_com_url: "https://leetcode.com/problems/intersection-of-multiple-arrays/"
---

# 2248. 多个数组求交集 / Intersection of Multiple Arrays

## 中文题目

给你一个二维整数数组 `nums` ，其中 `nums[i]` 是由 **不同** 正整数组成的一个非空数组，按 **升序排列** 返回一个数组，数组中的每个元素在 `nums` **所有数组** 中都出现过。

**示例 1：**

```
输入：nums = [[3,1,2,4,5],[1,2,3,4],[3,4,5,6]]
输出：[3,4]
解释：
nums[0] = [3,1,2,4,5]，nums[1] = [1,2,3,4]，nums[2] = [3,4,5,6]，在 nums 中每个数组中都出现的数字是 3 和 4 ，所以返回 [3,4] 。
```

**示例 2：**

```
输入：nums = [[1,2,3],[4,5,6]]
输出：[]
解释：
不存在同时出现在 nums[0] 和 nums[1] 的整数，所以返回一个空列表 [] 。
```

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= sum(nums[i].length) <= 1000`
- `1 <= nums[i][j] <= 1000`
- `nums[i]` 中的所有值 **互不相同**

## English Statement

Given a 2D integer array `nums` where `nums[i]` is a non-empty array of **distinct** positive integers, return *the list of integers that are present in **each array** of* `nums` *sorted in **ascending order***.

**Example 1:**

```
Input: nums = [[3,1,2,4,5],[1,2,3,4],[3,4,5,6]]
Output: [3,4]
Explanation: 
The only integers present in each of nums[0] = [3,1,2,4,5], nums[1] = [1,2,3,4], and nums[2] = [3,4,5,6] are 3 and 4, so we return [3,4].
```

**Example 2:**

```
Input: nums = [[1,2,3],[4,5,6]]
Output: []
Explanation: 
There does not exist any integer present both in nums[0] and nums[1], so we return an empty list [].
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= sum(nums[i].length) <= 1000`
- `1 <= nums[i][j] <= 1000`
- All the values of `nums[i]` are **unique**.

## Hints

- Keep a count of the number of times each integer occurs in nums.
- Since all integers of nums\[i\] are distinct, if an integer is present in each array, its count will be equal to the total number of arrays.

## Similar Questions

- [两个数组的交集](https://leetcode.cn/problems/intersection-of-two-arrays/) (Easy)
- [两个数组的交集 II](https://leetcode.cn/problems/intersection-of-two-arrays-ii/) (Easy)
- [找出所有行中最小公共元素](https://leetcode.cn/problems/find-smallest-common-element-in-all-rows/) (Medium)
- [三个有序数组的交集](https://leetcode.cn/problems/intersection-of-three-sorted-arrays/) (Easy)
- [找出两数组的不同](https://leetcode.cn/problems/find-the-difference-of-two-arrays/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def intersection(self, nums: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> intersection(vector<vector<int>>& nums) {
        
    }
};
```
