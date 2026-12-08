---
id: "3074"
slug: "apple-redistribution-into-boxes"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 76.2043795620438
likes: 45
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/apple-redistribution-into-boxes/"
leetcode_com_url: "https://leetcode.com/problems/apple-redistribution-into-boxes/"
---

# 3074. 重新分装苹果 / Apple Redistribution into Boxes

## 中文题目

给你一个长度为 `n` 的数组 `apple` 和另一个长度为 `m` 的数组 `capacity` 。

一共有 `n` 个包裹，其中第 `i` 个包裹中装着 `apple[i]` 个苹果。同时，还有 `m` 个箱子，第 `i` 个箱子的容量为 `capacity[i]` 个苹果。

请你选择一些箱子来将这 `n` 个包裹中的苹果重新分装到箱子中，返回你需要选择的箱子的 **最小** 数量。

**注意**，同一个包裹中的苹果可以分装到不同的箱子中。

**示例 1：**

```
输入：apple = [1,3,2], capacity = [4,3,1,5,2]
输出：2
解释：使用容量为 4 和 5 的箱子。
总容量大于或等于苹果的总数，所以可以完成重新分装。
```

**示例 2：**

```
输入：apple = [5,5,5], capacity = [2,4,2,7]
输出：4
解释：需要使用所有箱子。
```

**提示：**

- `1 <= n == apple.length <= 50`
- `1 <= m == capacity.length <= 50`
- `1 <= apple[i], capacity[i] <= 50`
- 输入数据保证可以将包裹中的苹果重新分装到箱子中。

## English Statement

You are given an array `apple` of size `n` and an array `capacity` of size `m`.

There are `n` packs where the `ith` pack contains `apple[i]` apples. There are `m` boxes as well, and the `ith` box has a capacity of `capacity[i]` apples.

Return *the **minimum** number of boxes you need to select to redistribute these* `n` *packs of apples into boxes*.

**Note** that, apples from the same pack can be distributed into different boxes.

**Example 1:**

```
Input: apple = [1,3,2], capacity = [4,3,1,5,2]
Output: 2
Explanation: We will use boxes with capacities 4 and 5.
It is possible to distribute the apples as the total capacity is greater than or equal to the total number of apples.
```

**Example 2:**

```
Input: apple = [5,5,5], capacity = [2,4,2,7]
Output: 4
Explanation: We will need to use all the boxes.
```

**Constraints:**

- `1 <= n == apple.length <= 50`
- `1 <= m == capacity.length <= 50`
- `1 <= apple[i], capacity[i] <= 50`
- The input is generated such that it's possible to redistribute packs of apples into boxes.

## Hints

- Sort array `capacity` in non-decreasing order.
- Greedily select boxes with the largest capacities to redistribute apples optimally.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumBoxes(self, apple: List[int], capacity: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumBoxes(vector<int>& apple, vector<int>& capacity) {
        
    }
};
```
