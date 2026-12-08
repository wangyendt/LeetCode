---
id: "2358"
slug: "maximum-number-of-groups-entering-a-competition"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","math","binary-search"]
ac_rate: 66.22479198984628
likes: 40
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-groups-entering-a-competition/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-groups-entering-a-competition/"
---

# 2358. 分组的最大数量 / Maximum Number of Groups Entering a Competition

## 中文题目

给你一个正整数数组 `grades` ，表示大学中一些学生的成绩。你打算将 **所有** 学生分为一些 **有序** 的非空分组，其中分组间的顺序满足以下全部条件：

- 第 `i` 个分组中的学生总成绩 **小于** 第 `(i + 1)` 个分组中的学生总成绩，对所有组均成立（除了最后一组）。
- 第 `i` 个分组中的学生总数 **小于** 第 `(i + 1)` 个分组中的学生总数，对所有组均成立（除了最后一组）。

返回可以形成的 **最大** 组数。

**示例 1：**

```
输入：grades = [10,6,12,7,3,5]
输出：3
解释：下面是形成 3 个分组的一种可行方法：
- 第 1 个分组的学生成绩为 grades = [12] ，总成绩：12 ，学生数：1
- 第 2 个分组的学生成绩为 grades = [6,7] ，总成绩：6 + 7 = 13 ，学生数：2
- 第 3 个分组的学生成绩为 grades = [10,3,5] ，总成绩：10 + 3 + 5 = 18 ，学生数：3 
可以证明无法形成超过 3 个分组。
```

**示例 2：**

```
输入：grades = [8,8]
输出：1
解释：只能形成 1 个分组，因为如果要形成 2 个分组的话，会导致每个分组中的学生数目相等。
```

**提示：**

- `1 <= grades.length <= 105`
- `1 <= grades[i] <= 105`

## English Statement

You are given a positive integer array `grades` which represents the grades of students in a university. You would like to enter **all** these students into a competition in **ordered** non-empty groups, such that the ordering meets the following conditions:

- The sum of the grades of students in the `ith` group is **less than** the sum of the grades of students in the `(i + 1)th` group, for all groups (except the last).
- The total number of students in the `ith` group is **less than** the total number of students in the `(i + 1)th` group, for all groups (except the last).

Return *the **maximum** number of groups that can be formed*.

**Example 1:**

```
Input: grades = [10,6,12,7,3,5]
Output: 3
Explanation: The following is a possible way to form 3 groups of students:
- 1st group has the students with grades = [12]. Sum of grades: 12. Student count: 1
- 2nd group has the students with grades = [6,7]. Sum of grades: 6 + 7 = 13. Student count: 2
- 3rd group has the students with grades = [10,3,5]. Sum of grades: 10 + 3 + 5 = 18. Student count: 3
It can be shown that it is not possible to form more than 3 groups.
```

**Example 2:**

```
Input: grades = [8,8]
Output: 1
Explanation: We can only form 1 group, since forming 2 groups would lead to an equal number of students in both groups.
```

**Constraints:**

- `1 <= grades.length <= 105`
- `1 <= grades[i] <= 105`

## Hints

- Would it be easier to place the students into valid groups after sorting them based on their grades in ascending order?
- Notice that, after sorting, we can separate them into groups of sizes 1, 2, 3, and so on.
- If the last group is invalid, we can merge it with the previous group.
- This creates the maximum number of groups because we always greedily form the smallest possible group.

## Similar Questions

- [堆叠长方体的最大高度](https://leetcode.cn/problems/maximum-height-by-stacking-cuboids/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maximumGroups(self, grades: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumGroups(vector<int>& grades) {
        
    }
};
```
