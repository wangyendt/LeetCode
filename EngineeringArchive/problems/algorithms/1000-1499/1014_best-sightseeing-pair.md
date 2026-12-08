---
id: "1014"
slug: "best-sightseeing-pair"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 59.44231630267151
likes: 509
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/best-sightseeing-pair/"
leetcode_com_url: "https://leetcode.com/problems/best-sightseeing-pair/"
---

# 1014. 最佳观光组合 / Best Sightseeing Pair

## 中文题目

给你一个正整数数组 `values`，其中 `values[i]` 表示第 `i` 个观光景点的评分，并且两个景点 `i` 和 `j` 之间的 **距离** 为 `j - i`。

一对景点（`i < j`）组成的观光组合的得分为 `values[i] + values[j] + i - j` ，也就是景点的评分之和 **减去** 它们两者之间的距离。

返回一对观光景点能取得的最高分。

**示例 1：**

```
输入：values = [8,1,5,2,6]
输出：11
解释：i = 0, j = 2, values[i] + values[j] + i - j = 8 + 5 + 0 - 2 = 11
```

**示例 2：**

```
输入：values = [1,2]
输出：2
```

**提示：**

- `2 <= values.length <= 5 * 104`
- `1 <= values[i] <= 1000`

## English Statement

You are given an integer array `values` where values\[i\] represents the value of the `ith` sightseeing spot. Two sightseeing spots `i` and `j` have a **distance** `j - i` between them.

The score of a pair (`i < j`) of sightseeing spots is `values[i] + values[j] + i - j`: the sum of the values of the sightseeing spots, minus the distance between them.

Return *the maximum score of a pair of sightseeing spots*.

**Example 1:**

```
Input: values = [8,1,5,2,6]
Output: 11
Explanation: i = 0, j = 2, values[i] + values[j] + i - j = 8 + 5 + 0 - 2 = 11
```

**Example 2:**

```
Input: values = [1,2]
Output: 2
```

**Constraints:**

- `2 <= values.length <= 5 * 104`
- `1 <= values[i] <= 1000`

## Hints

- Can you tell the best sightseeing spot in one pass (ie. as you iterate over the input?) What should we store or keep track of as we iterate to do this?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxScoreSightseeingPair(self, values: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxScoreSightseeingPair(vector<int>& values) {
        
    }
};
```
