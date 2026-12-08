---
id: "3024"
slug: "type-of-triangle"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math","polygons","sorting"]
ac_rate: 60.70743012313311
likes: 20
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/type-of-triangle/"
leetcode_com_url: "https://leetcode.com/problems/type-of-triangle/"
---

# 3024. 三角形类型 / Type of Triangle

## 中文题目

给你一个下标从 **0** 开始长度为 `3` 的整数数组 `nums` ，需要用它们来构造三角形。

- 如果一个三角形的所有边长度相等，那么这个三角形称为 **equilateral** 。
- 如果一个三角形恰好有两条边长度相等，那么这个三角形称为 **isosceles** 。
- 如果一个三角形三条边的长度互不相同，那么这个三角形称为 **scalene** 。

如果这个数组无法构成一个三角形，请你返回字符串 `"none"` ，否则返回一个字符串表示这个三角形的类型。

**示例 1：**

```
输入：nums = [3,3,3]
输出："equilateral"
解释：由于三条边长度相等，所以可以构成一个等边三角形，返回 "equilateral" 。
```

**示例 2：**

```
输入：nums = [3,4,5]
输出："scalene"
解释：
nums[0] + nums[1] = 3 + 4 = 7 ，大于 nums[2] = 5 。
nums[0] + nums[2] = 3 + 5 = 8 ，大于 nums[1] = 4 。
nums[1] + nums[2] = 4 + 5 = 9 ，大于 nums[0] = 3 。
由于任意两边之和都大于第三边，所以可以构成一个三角形，因为三条边的长度互不相等，所以返回 "scalene"。
```

**提示：**

- `nums.length == 3`
- `1 <= nums[i] <= 100`

## English Statement

You are given a **0-indexed** integer array `nums` of size `3` which can form the sides of a triangle.

- A triangle is called **equilateral** if it has all sides of equal length.
- A triangle is called **isosceles** if it has exactly two sides of equal length.
- A triangle is called **scalene** if all its sides are of different lengths.

Return *a string representing* *the type of triangle that can be formed* *or* `"none"` *if it **cannot** form a triangle.*

**Example 1:**

```
Input: nums = [3,3,3]
Output: "equilateral"
Explanation: Since all the sides are of equal length, therefore, it will form an equilateral triangle.
```

**Example 2:**

```
Input: nums = [3,4,5]
Output: "scalene"
Explanation: 
nums[0] + nums[1] = 3 + 4 = 7, which is greater than nums[2] = 5.
nums[0] + nums[2] = 3 + 5 = 8, which is greater than nums[1] = 4.
nums[1] + nums[2] = 4 + 5 = 9, which is greater than nums[0] = 3. 
Since the sum of the two sides is greater than the third side for all three cases, therefore, it can form a triangle.
As all the sides are of different lengths, it will form a scalene triangle.
```

**Constraints:**

- `nums.length == 3`
- `1 <= nums[i] <= 100`

## Hints

- The condition for a valid triangle is that for any two sides, the sum of their lengths must be greater than the third side.
- Simply count the number of unique edge lengths after checking it’s a valid triangle.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def triangleType(self, nums: List[int]) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string triangleType(vector<int>& nums) {
        
    }
};
```
