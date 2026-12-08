---
id: "1515"
slug: "best-position-for-a-service-centre"
difficulty: "Hard"
category: "Algorithms"
tags: ["geometry","array","math","randomized"]
ac_rate: 36.299821534800714
likes: 73
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/best-position-for-a-service-centre/"
leetcode_com_url: "https://leetcode.com/problems/best-position-for-a-service-centre/"
---

# 1515. 服务中心的最佳位置 / Best Position for a Service Centre

## 中文题目

一家快递公司希望在新城市建立新的服务中心。公司统计了该城市所有客户在二维地图上的坐标，并希望能够以此为依据为新的服务中心选址：使服务中心 **到所有客户的欧几里得距离的总和最小** 。

给你一个数组 `positions` ，其中 `positions[i] = [xi, yi]` 表示第 `i` 个客户在二维地图上的位置，返回到所有客户的 **欧几里得距离的最小总和 。**

换句话说，请你为服务中心选址，该位置的坐标 `[xcentre, ycentre]` 需要使下面的公式取到最小值：

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/07/12/q4_edited.jpg)

与真实值误差在 `10-5`之内的答案将被视作正确答案。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/07/12/q4_e1.jpg)

```
输入：positions = [[0,1],[1,0],[1,2],[2,1]]
输出：4.00000
解释：如图所示，你可以选 [xcentre, ycentre] = [1, 1] 作为新中心的位置，这样一来到每个客户的距离就都是 1，所有距离之和为 4 ，这也是可以找到的最小值。
```

**示例 2：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/07/12/q4_e3.jpg)

```
输入：positions = [[1,1],[3,3]]
输出：2.82843
解释：欧几里得距离可能的最小总和为 sqrt(2) + sqrt(2) = 2.82843
```

**提示：**

- `1 <= positions.length <= 50`
- `positions[i].length == 2`
- `0 <= xi, yi <= 100`

## English Statement

A delivery company wants to build a new service center in a new city. The company knows the positions of all the customers in this city on a 2D-Map and wants to build the new center in a position such that **the sum of the euclidean distances to all customers is minimum**.

Given an array `positions` where `positions[i] = [xi, yi]` is the position of the `ith` customer on the map, return *the minimum sum of the euclidean distances* to all customers.

In other words, you need to choose the position of the service center `[xcentre, ycentre]` such that the following formula is minimized:

![](https://assets.leetcode.com/uploads/2020/06/25/q4_edited.jpg)

Answers within `10-5` of the actual value will be accepted.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/06/25/q4_e1.jpg)

```
Input: positions = [[0,1],[1,0],[1,2],[2,1]]
Output: 4.00000
Explanation: As shown, you can see that choosing [xcentre, ycentre] = [1, 1] will make the distance to each customer = 1, the sum of all distances is 4 which is the minimum possible we can achieve.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/06/25/q4_e3.jpg)

```
Input: positions = [[1,1],[3,3]]
Output: 2.82843
Explanation: The minimum possible sum of distances = sqrt(2) + sqrt(2) = 2.82843
```

**Constraints:**

- `1 <= positions.length <= 50`
- `positions[i].length == 2`
- `0 <= xi, yi <= 100`

## Hints

- The problem can be reworded as, giving a set of points on a 2d-plane, return the geometric median.
- Loop over each triplet of points (positions\[i\], positions\[j\], positions\[k\]) where i < j < k, get the centre of the circle which goes throw the 3 points, check if all other points lie in this circle.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def getMinDistSum(self, positions: list[list[int]]) -> float:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    double getMinDistSum(vector<vector<int>>& positions) {
        
    }
};
```
