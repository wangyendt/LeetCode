---
id: "135"
slug: "candy"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array"]
ac_rate: 48.820519818470075
likes: 1815
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/candy/"
leetcode_com_url: "https://leetcode.com/problems/candy/"
---

# 135. 分发糖果 / Candy

## 中文题目

`n` 个孩子站成一排。

给你一个整数数组 `ratings` 表示每个孩子的评分。

你需要按照以下要求，给这些孩子分发糖果：

- 每个孩子 **至少** 分配到 `1` 个糖果。
- 相邻两个孩子中，评分 **更高** 的那个会获得更多的糖果。

请你给每个孩子分发糖果，计算并返回需要准备的 **最少** 糖果数目。

**示例 1：**

```
输入：ratings = [1,0,2]
输出：5
解释：你可以分别给第一个、第二个、第三个孩子分发 2、1、2 颗糖果。
```

**示例 2：**

```
输入：ratings = [1,2,2]
输出：4
解释：你可以分别给第一个、第二个、第三个孩子分发 1、2、1 颗糖果。
     第三个孩子只得到 1 颗糖果，这满足题面中的两个条件。
```

**提示：**

- `1 <= n == ratings.length <= 5 * 104`
- `0 <= ratings[i] <= 5 * 104`

## English Statement

There are `n` children standing in a line.

Each child is assigned a rating value given in the integer array `ratings`.

You are giving candies to these children subjected to the following requirements:

- Each child must have **at least** one candy.
- Children with a **higher** rating get more candies than their neighbors.

Return the **minimum** number of candies you need to have to distribute the candies to the children.

**Example 1:**

```
Input: ratings = [1,0,2]
Output: 5
Explanation: You can allocate to the first, second and third child with 2, 1, 2 candies respectively.
```

**Example 2:**

```
Input: ratings = [1,2,2]
Output: 4
Explanation: You can allocate to the first, second and third child with 1, 2, 1 candies respectively.
The third child gets 1 candy because it satisfies the above two conditions.
```

**Constraints:**

- `1 <= n == ratings.length <= 5 * 104`
- `0 <= ratings[i] <= 5 * 104`

## Hints

_No hints available._

## Similar Questions

- [最小化网格中的最大值](https://leetcode.cn/problems/minimize-maximum-value-in-a-grid/) (Hard)
- [使矩阵满足条件的最少操作次数](https://leetcode.cn/problems/minimum-number-of-operations-to-satisfy-conditions/) (Medium)
- [判断矩阵是否满足条件](https://leetcode.cn/problems/check-if-grid-satisfies-conditions/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def candy(self, ratings: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int candy(vector<int>& ratings) {
        
    }
};
```
