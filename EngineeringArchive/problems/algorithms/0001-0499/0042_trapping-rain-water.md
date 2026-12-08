---
id: "42"
slug: "trapping-rain-water"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","array","two-pointers","dynamic-programming","monotonic-stack"]
ac_rate: 66.17908594888772
likes: 6500
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/trapping-rain-water/"
leetcode_com_url: "https://leetcode.com/problems/trapping-rain-water/"
---

# 42. 接雨水 / Trapping Rain Water

## 中文题目

给定 `n` 个非负整数表示每个宽度为 `1` 的柱子的高度图，计算按此排列的柱子，下雨之后能接多少雨水。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2018/10/22/rainwatertrap.png)

```
输入：height = [0,1,0,2,1,0,1,3,2,1,2,1]
输出：6
解释：上面是由数组 [0,1,0,2,1,0,1,3,2,1,2,1] 表示的高度图，在这种情况下，可以接 6 个单位的雨水（蓝色部分表示雨水）。 
```

**示例 2：**

```
输入：height = [4,2,0,3,2,5]
输出：9
```

**提示：**

- `n == height.length`
- `1 <= n <= 2 * 104`
- `0 <= height[i] <= 105`

## English Statement

Given `n` non-negative integers representing an elevation map where the width of each bar is `1`, compute how much water it can trap after raining.

**Example 1:**

![](https://assets.leetcode.com/uploads/2018/10/22/rainwatertrap.png)

```
Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
Explanation: The above elevation map (black section) is represented by array [0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water (blue section) are being trapped.
```

**Example 2:**

```
Input: height = [4,2,0,3,2,5]
Output: 9
```

**Constraints:**

- `n == height.length`
- `1 <= n <= 2 * 104`
- `0 <= height[i] <= 105`

## Hints

_No hints available._

## Similar Questions

- [盛最多水的容器](https://leetcode.cn/problems/container-with-most-water/) (Medium)
- [除了自身以外数组的乘积](https://leetcode.cn/problems/product-of-array-except-self/) (Medium)
- [接雨水 II](https://leetcode.cn/problems/trapping-rain-water-ii/) (Hard)
- [倒水](https://leetcode.cn/problems/pour-water/) (Medium)
- [有序三元组中的最大值 II](https://leetcode.cn/problems/maximum-value-of-an-ordered-triplet-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def trap(self, height: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int trap(vector<int>& height) {
        
    }
};
```
