---
id: "1349"
slug: "maximum-students-taking-exam"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","dynamic-programming","bitmask","matrix","minimum-cut","bipartite-graph","maximum-flow","matching-graph","maximum-matching","edmonds-karp-algorithm","dinics-algorithm","mpm-algorithm","push-relabel-algorithm","flow-network"]
ac_rate: 63.61035517409811
likes: 251
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-students-taking-exam/"
leetcode_com_url: "https://leetcode.com/problems/maximum-students-taking-exam/"
---

# 1349. 参加考试的最大学生数 / Maximum Students Taking Exam

## 中文题目

给你一个 `m * n` 的矩阵 `seats` 表示教室中的座位分布。如果座位是坏的（不可用），就用 `'#'` 表示；否则，用 `'.'` 表示。

学生可以看到左侧、右侧、左上、右上这四个方向上紧邻他的学生的答卷，但是看不到直接坐在他前面或者后面的学生的答卷。请你计算并返回该考场可以容纳的同时参加考试且无法作弊的 **最大** 学生人数。

学生必须坐在状况良好的座位上。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/02/09/image.png)

```
输入：seats = [["#",".","#","#",".","#"],
              [".","#","#","#","#","."],
              ["#",".","#","#",".","#"]]
输出：4
解释：教师可以让 4 个学生坐在可用的座位上，这样他们就无法在考试中作弊。 
```

**示例 2：**

```
输入：seats = [[".","#"],
              ["#","#"],
              ["#","."],
              ["#","#"],
              [".","#"]]
输出：3
解释：让所有学生坐在可用的座位上。
```

**示例 3：**

```
输入：seats = [["#",".",".",".","#"],
              [".","#",".","#","."],
              [".",".","#",".","."],
              [".","#",".","#","."],
              ["#",".",".",".","#"]]
输出：10
解释：让学生坐在第 1、3 和 5 列的可用座位上。
```

**提示：**

- `seats` 只包含字符 `'.' 和``'#'`
- `m == seats.length`
- `n == seats[i].length`
- `1 <= m <= 8`
- `1 <= n <= 8`

## English Statement

Given a `m * n` matrix `seats` that represent seats distributions in a classroom. If a seat is broken, it is denoted by `'#'` character otherwise it is denoted by a `'.'` character.

Students can see the answers of those sitting next to the left, right, upper left and upper right, but he cannot see the answers of the student sitting directly in front or behind him. Return the **maximum** number of students that can take the exam together without any cheating being possible.

Students must be placed in seats in good condition.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/01/29/image.png)

```
Input: seats = [["#",".","#","#",".","#"],
                [".","#","#","#","#","."],
                ["#",".","#","#",".","#"]]
Output: 4
Explanation: Teacher can place 4 students in available seats so they don't cheat on the exam. 
```

**Example 2:**

```
Input: seats = [[".","#"],
                ["#","#"],
                ["#","."],
                ["#","#"],
                [".","#"]]
Output: 3
Explanation: Place all students in available seats. 

```

**Example 3:**

```
Input: seats = [["#",".",".",".","#"],
                [".","#",".","#","."],
                [".",".","#",".","."],
                [".","#",".","#","."],
                ["#",".",".",".","#"]]
Output: 10
Explanation: Place students in available seats in column 1, 3 and 5.
```

**Constraints:**

- `seats` contains only characters `'.' and``'#'.`
- `m == seats.length`
- `n == seats[i].length`
- `1 <= m <= 8`
- `1 <= n <= 8`

## Hints

- Students in row i only can see exams in row i+1.
- Use Dynamic programming to compute the result given a (current row, bitmask people seated in previous row).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxStudents(self, seats: list[list[str]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxStudents(vector<vector<char>>& seats) {
        
    }
};
```
