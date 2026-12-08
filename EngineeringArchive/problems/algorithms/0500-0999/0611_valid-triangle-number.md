---
id: "611"
slug: "valid-triangle-number"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","two-pointers","binary-search","sorting"]
ac_rate: 55.537181042220986
likes: 726
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/valid-triangle-number/"
leetcode_com_url: "https://leetcode.com/problems/valid-triangle-number/"
---

# 611. 有效三角形的个数 / Valid Triangle Number

## 中文题目

给定一个包含非负整数的数组 `nums` ，返回其中可以组成三角形三条边的三元组个数。

**示例 1:**

```
输入: nums = [2,2,3,4]
输出: 3
解释:有效的组合是: 
2,3,4 (使用第一个 2)
2,3,4 (使用第二个 2)
2,2,3
```

**示例 2:**

```
输入: nums = [4,2,3,4]
输出: 4
```

**提示:**

- `1 <= nums.length <= 1000`
- `0 <= nums[i] <= 1000`

## English Statement

Given an integer array `nums`, return *the number of triplets chosen from the array that can make triangles if we take them as side lengths of a triangle*.

**Example 1:**

```
Input: nums = [2,2,3,4]
Output: 3
Explanation: Valid combinations are: 
2,3,4 (using the first 2)
2,3,4 (using the second 2)
2,2,3
```

**Example 2:**

```
Input: nums = [4,2,3,4]
Output: 4
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `0 <= nums[i] <= 1000`

## Hints

_No hints available._

## Similar Questions

- [较小的三数之和](https://leetcode.cn/problems/3sum-smaller/) (Medium)
- [找到最大周长的多边形](https://leetcode.cn/problems/find-polygon-with-the-largest-perimeter/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def triangleNumber(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int triangleNumber(vector<int>& nums) {
        
    }
};
```
