---
id: "3200"
slug: "maximum-height-of-a-triangle"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","enumeration"]
ac_rate: 62.55126316981987
likes: 35
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-height-of-a-triangle/"
leetcode_com_url: "https://leetcode.com/problems/maximum-height-of-a-triangle/"
---

# 3200. 三角形的最大高度 / Maximum Height of a Triangle

## 中文题目

给你两个整数 `red` 和 `blue`，分别表示红色球和蓝色球的数量。你需要使用这些球来组成一个三角形，满足第 1 行有 1 个球，第 2 行有 2 个球，第 3 行有 3 个球，依此类推。

每一行的球必须是 **相同** 颜色，且相邻行的颜色必须 **不同**。

返回可以实现的三角形的 **最大** 高度。

**示例 1：**

**输入：** red = 2, blue = 4

**输出：** 3

**解释：**

![](https://assets.leetcode.com/uploads/2024/06/16/brb.png)

上图显示了唯一可能的排列方式。

**示例 2：**

**输入：** red = 2, blue = 1

**输出：** 2

**解释：**

![](https://assets.leetcode.com/uploads/2024/06/16/br.png)  
 上图显示了唯一可能的排列方式。

**示例 3：**

**输入：** red = 1, blue = 1

**输出：** 1

**示例 4：**

**输入：** red = 10, blue = 1

**输出：** 2

**解释：**

![](https://assets.leetcode.com/uploads/2024/06/16/br.png)  
 上图显示了唯一可能的排列方式。

**提示：**

- `1 <= red, blue <= 100`

## English Statement

You are given two integers `red` and `blue` representing the count of red and blue colored balls. You have to arrange these balls to form a triangle such that the 1<sup>st</sup> row will have 1 ball, the 2<sup>nd</sup> row will have 2 balls, the 3<sup>rd</sup> row will have 3 balls, and so on.

All the balls in a particular row should be the **same** color, and adjacent rows should have **different** colors.

Return the **maximum** *height of the triangle* that can be achieved.

**Example 1:**

**Input:** red = 2, blue = 4

**Output:** 3

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/06/16/brb.png)

The only possible arrangement is shown above.

**Example 2:**

**Input:** red = 2, blue = 1

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/06/16/br.png)  
 The only possible arrangement is shown above.

**Example 3:**

**Input:** red = 1, blue = 1

**Output:** 1

**Example 4:**

**Input:** red = 10, blue = 1

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/06/16/br.png)  
 The only possible arrangement is shown above.

**Constraints:**

- `1 <= red, blue <= 100`

## Hints

- Count the max height using both possibilities. That is, red ball as top and blue ball as top.
- For counting the max height, use a simple for loop and remove the number of balls required at this level.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxHeightOfTriangle(self, red: int, blue: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxHeightOfTriangle(int red, int blue) {
        
    }
};
```
