---
id: "624"
slug: "maximum-distance-in-arrays"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array"]
ac_rate: 45.52165523894842
likes: 203
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-distance-in-arrays/"
leetcode_com_url: "https://leetcode.com/problems/maximum-distance-in-arrays/"
---

# 624. 数组列表中的最大距离 / Maximum Distance in Arrays

## 中文题目

给定 `m` 个数组，每个数组都已经按照升序排好序了。

现在你需要从两个不同的数组中选择两个整数（每个数组选一个）并且计算它们的距离。两个整数 `a` 和 `b` 之间的距离定义为它们差的绝对值 `|a-b|` 。

返回最大距离。

**示例 1：**

```
输入：[[1,2,3],[4,5],[1,2,3]]
输出：4
解释：
一种得到答案 4 的方法是从第一个数组或者第三个数组中选择 1，同时从第二个数组中选择 5 。
```

**示例 2：**

```
输入：arrays = [[1],[1]]
输出：0
```

**提示：**

- `m == arrays.length`
- `2 <= m <= 105`
- `1 <= arrays[i].length <= 500`
- `-104 <= arrays[i][j] <= 104`
- `arrays[i]` 以 **升序** 排序。
- 所有数组中最多有 `105` 个整数。

## English Statement

You are given `m` `arrays`, where each array is sorted in **ascending order**.

You can pick up two integers from two different arrays (each array picks one) and calculate the distance. We define the distance between two integers `a` and `b` to be their absolute difference `|a - b|`.

Return *the maximum distance*.

**Example 1:**

```
Input: arrays = [[1,2,3],[4,5],[1,2,3]]
Output: 4
Explanation: One way to reach the maximum distance 4 is to pick 1 in the first or third array and pick 5 in the second array.
```

**Example 2:**

```
Input: arrays = [[1],[1]]
Output: 0
```

**Constraints:**

- `m == arrays.length`
- `2 <= m <= 105`
- `1 <= arrays[i].length <= 500`
- `-104 <= arrays[i][j] <= 104`
- `arrays[i]` is sorted in **ascending order**.
- There will be at most `105` integers in all the arrays.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxDistance(self, arrays: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxDistance(vector<vector<int>>& arrays) {
        
    }
};
```
