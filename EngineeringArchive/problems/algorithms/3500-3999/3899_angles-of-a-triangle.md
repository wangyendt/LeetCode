---
id: "3899"
slug: "angles-of-a-triangle"
difficulty: "Medium"
category: "Algorithms"
tags: ["geometry","array","math"]
ac_rate: 63.903668440212826
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/angles-of-a-triangle/"
leetcode_com_url: "https://leetcode.com/problems/angles-of-a-triangle/"
---

# 3899. 三角形的内角度数 / Angles of a Triangle

## 中文题目

给你一个长度为 3 的正整数数组 `sides`。

判断是否能够由 `sides` 中的三个元素作为边长，构成一个 **面积为正** 的三角形。

如果可以构成这样的三角形，返回一个包含 3 个浮点数的数组，表示该三角形的三个 **内角**（单位为 **度**），并按 **非递减顺序** 排序。否则，返回一个空数组。

与真实答案的误差在 `10-5` 以内的结果都将被视为正确。

**示例 1：**

**输入：** sides = \[3,4,5\]

**输出：** \[36.86990,53.13010,90.00000\]

**解释：**

边长为 3、4、5 时，可以构成一个直角三角形。该三角形的三个内角分别约为 36.869897646°、53.130102354° 和 90°。

**示例 2：**

**输入：** sides = \[2,4,2\]

**输出：** \[\]

**解释：**

边长为 2、4、2 时，无法构成一个面积为正的三角形。

**提示：**

- `sides.length == 3`
- `1 <= sides[i] <= 1000`

## English Statement

You are given a positive integer array `sides` of length 3.

Determine if there exists a triangle with **positive** area whose three side lengths are given by the elements of `sides`.

If such a triangle exists, return an array of three floating-point numbers representing its internal angles (in **degrees**), **sorted** in **non-decreasing** order. Otherwise, return an empty array.

Answers within `10-5` of the actual answer will be accepted.

**Example 1:**

**Input:** sides = \[3,4,5\]

**Output:** \[36.86990,53.13010,90.00000\]

**Explanation:**

You can form a right-angled triangle with side lengths 3, 4, and 5. The internal angles of this triangle are approximately 36.869897646, 53.130102354, and 90 degrees respectively.

**Example 2:**

**Input:** sides = \[2,4,2\]

**Output:** \[\]

**Explanation:**

You cannot form a triangle with positive area using side lengths 2, 4, and 2.

**Constraints:**

- `sides.length == 3`
- `1 <= sides[i] <= 1000`

## Hints

- Sort the sides first, then check the triangle inequality: after sorting, it is enough to verify `a + b > c`.
- If valid, use the law of cosines to compute each angle in radians, then convert to degrees.
- Sort the three angles before returning; if the triangle is invalid, return an empty array.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def internalAngles(self, sides: list[int]) -> list[float]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<double> internalAngles(vector<int>& sides) {
        
    }
};
```
