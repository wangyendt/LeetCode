---
id: "2848"
slug: "points-that-intersect-with-cars"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","prefix-sum"]
ac_rate: 76.56084765795094
likes: 66
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/points-that-intersect-with-cars/"
leetcode_com_url: "https://leetcode.com/problems/points-that-intersect-with-cars/"
---

# 2848. 与车相交的点 / Points That Intersect With Cars

## 中文题目

给你一个下标从 **0** 开始的二维整数数组 `nums` 表示汽车停放在数轴上的坐标。对于任意下标 `i`，`nums[i] = [starti, endi]` ，其中 `starti` 是第 `i` 辆车的起点，`endi` 是第 `i` 辆车的终点。

返回数轴上被车 **任意部分** 覆盖的整数点的数目。

**示例 1：**

```
输入：nums = [[3,6],[1,5],[4,7]]
输出：7
解释：从 1 到 7 的所有点都至少与一辆车相交，因此答案为 7 。
```

**示例 2：**

```
输入：nums = [[1,3],[5,8]]
输出：7
解释：1、2、3、5、6、7、8 共计 7 个点满足至少与一辆车相交，因此答案为 7 。
```

**提示：**

- `1 <= nums.length <= 100`
- `nums[i].length == 2`
- `1 <= starti <= endi <= 100`

## English Statement

You are given a **0-indexed** 2D integer array `nums` representing the coordinates of the cars parking on a number line. For any index `i`, `nums[i] = [starti, endi]` where `starti` is the starting point of the `ith` car and `endi` is the ending point of the `ith` car.

Return *the number of integer points on the line that are covered with **any part** of a car.*

**Example 1:**

```
Input: nums = [[3,6],[1,5],[4,7]]
Output: 7
Explanation: All the points from 1 to 7 intersect at least one car, therefore the answer would be 7.
```

**Example 2:**

```
Input: nums = [[1,3],[5,8]]
Output: 7
Explanation: Points intersecting at least one car are 1, 2, 3, 5, 6, 7, 8. There are a total of 7 points, therefore the answer would be 7.
```

**Constraints:**

- `1 <= nums.length <= 100`
- `nums[i].length == 2`
- `1 <= starti <= endi <= 100`

## Hints

- Sort the array according to first element and then starting from the `0th` index remove the overlapping parts and return the count of non-overlapping points.

## Similar Questions

- [合并区间](https://leetcode.cn/problems/merge-intervals/) (Medium)
- [会议室](https://leetcode.cn/problems/meeting-rooms/) (Easy)
- [会议室 II](https://leetcode.cn/problems/meeting-rooms-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numberOfPoints(self, nums: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfPoints(vector<vector<int>>& nums) {
        
    }
};
```
