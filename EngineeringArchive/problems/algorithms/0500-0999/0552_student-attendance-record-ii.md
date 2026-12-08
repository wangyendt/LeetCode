---
id: "552"
slug: "student-attendance-record-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["dynamic-programming"]
ac_rate: 62.62431389598392
likes: 364
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/student-attendance-record-ii/"
leetcode_com_url: "https://leetcode.com/problems/student-attendance-record-ii/"
---

# 552. 学生出勤记录 II / Student Attendance Record II

## 中文题目

可以用字符串表示一个学生的出勤记录，其中的每个字符用来标记当天的出勤情况（缺勤、迟到、到场）。记录中只含下面三种字符：

- `'A'`：Absent，缺勤
- `'L'`：Late，迟到
- `'P'`：Present，到场

如果学生能够 **同时** 满足下面两个条件，则可以获得出勤奖励：

- 按 **总出勤** 计，学生缺勤（`'A'`）**严格** 少于两天。
- 学生 **不会** 存在 **连续** 3 天或 **连续** 3 天以上的迟到（`'L'`）记录。

给你一个整数 `n` ，表示出勤记录的长度（次数）。请你返回记录长度为 `n` 时，可能获得出勤奖励的记录情况 **数量** 。答案可能很大，所以返回对 `109 + 7` **取余** 的结果。

**示例 1：**

```
输入：n = 2
输出：8
解释：
有 8 种长度为 2 的记录将被视为可奖励：
"PP" , "AP", "PA", "LP", "PL", "AL", "LA", "LL" 
只有"AA"不会被视为可奖励，因为缺勤次数为 2 次（需要少于 2 次）。
```

**示例 2：**

```
输入：n = 1
输出：3
```

**示例 3：**

```
输入：n = 10101
输出：183236316
```

**提示：**

- `1 <= n <= 105`

## English Statement

An attendance record for a student can be represented as a string where each character signifies whether the student was absent, late, or present on that day. The record only contains the following three characters:

- `'A'`: Absent.
- `'L'`: Late.
- `'P'`: Present.

Any student is eligible for an attendance award if they meet **both** of the following criteria:

- The student was absent (`'A'`) for **strictly** fewer than 2 days **total**.
- The student was **never** late (`'L'`) for 3 or more **consecutive** days.

Given an integer `n`, return *the **number** of possible attendance records of length* `n` *that make a student eligible for an attendance award. The answer may be very large, so return it **modulo*** `109 + 7`.

**Example 1:**

```
Input: n = 2
Output: 8
Explanation: There are 8 records with length 2 that are eligible for an award:
"PP", "AP", "PA", "LP", "PL", "AL", "LA", "LL"
Only "AA" is not eligible because there are 2 absences (there need to be fewer than 2).
```

**Example 2:**

```
Input: n = 1
Output: 3
```

**Example 3:**

```
Input: n = 10101
Output: 183236316
```

**Constraints:**

- `1 <= n <= 105`

## Hints

_No hints available._

## Similar Questions

- [学生出勤记录 I](https://leetcode.cn/problems/student-attendance-record-i/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def checkRecord(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int checkRecord(int n) {
        
    }
};
```
