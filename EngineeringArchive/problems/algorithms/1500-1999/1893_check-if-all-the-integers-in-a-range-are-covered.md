---
id: "1893"
slug: "check-if-all-the-integers-in-a-range-are-covered"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","prefix-sum"]
ac_rate: 59.59561861970224
likes: 167
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-all-the-integers-in-a-range-are-covered/"
leetcode_com_url: "https://leetcode.com/problems/check-if-all-the-integers-in-a-range-are-covered/"
---

# 1893. 检查是否区域内所有整数都被覆盖 / Check if All the Integers in a Range Are Covered

## 中文题目

给你一个二维整数数组 `ranges` 和两个整数 `left` 和 `right` 。每个 `ranges[i] = [starti, endi]` 表示一个从 `starti` 到 `endi` 的 **闭区间** 。

如果闭区间 `[left, right]` 内每个整数都被 `ranges` 中 **至少一个** 区间覆盖，那么请你返回 `true` ，否则返回 `false` 。

已知区间 `ranges[i] = [starti, endi]` ，如果整数 `x` 满足 `starti <= x <= endi` ，那么我们称整数`x` 被覆盖了。

**示例 1：**

```
输入：ranges = [[1,2],[3,4],[5,6]], left = 2, right = 5
输出：true
解释：2 到 5 的每个整数都被覆盖了：
- 2 被第一个区间覆盖。
- 3 和 4 被第二个区间覆盖。
- 5 被第三个区间覆盖。
```

**示例 2：**

```
输入：ranges = [[1,10],[10,20]], left = 21, right = 21
输出：false
解释：21 没有被任何一个区间覆盖。
```

**提示：**

- `1 <= ranges.length <= 50`
- `1 <= starti <= endi <= 50`
- `1 <= left <= right <= 50`

## English Statement

You are given a 2D integer array `ranges` and two integers `left` and `right`. Each `ranges[i] = [starti, endi]` represents an **inclusive** interval between `starti` and `endi`.

Return `true` *if each integer in the inclusive range* `[left, right]` *is covered by **at least one** interval in* `ranges`. Return `false` *otherwise*.

An integer `x` is covered by an interval `ranges[i] = [starti, endi]` if `starti <= x <= endi`.

**Example 1:**

```
Input: ranges = [[1,2],[3,4],[5,6]], left = 2, right = 5
Output: true
Explanation: Every integer between 2 and 5 is covered:
- 2 is covered by the first range.
- 3 and 4 are covered by the second range.
- 5 is covered by the third range.
```

**Example 2:**

```
Input: ranges = [[1,10],[10,20]], left = 21, right = 21
Output: false
Explanation: 21 is not covered by any range.
```

**Constraints:**

- `1 <= ranges.length <= 50`
- `1 <= starti <= endi <= 50`
- `1 <= left <= right <= 50`

## Hints

- Iterate over every integer point in the range \[left, right\].
- For each of these points check if it is included in one of the ranges.

## Similar Questions

- [寻找最大长度的未覆盖区间](https://leetcode.cn/problems/find-maximal-uncovered-ranges/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def isCovered(self, ranges: list[list[int]], left: int, right: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isCovered(vector<vector<int>>& ranges, int left, int right) {
        
    }
};
```
