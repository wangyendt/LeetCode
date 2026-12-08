---
id: "630"
slug: "course-schedule-iii"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","sorting","heap-priority-queue"]
ac_rate: 49.17552183874867
likes: 658
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/course-schedule-iii/"
leetcode_com_url: "https://leetcode.com/problems/course-schedule-iii/"
---

# 630. 课程表 III / Course Schedule III

## 中文题目

这里有 `n` 门不同的在线课程，按从 `1` 到 `n` 编号。给你一个数组 `courses` ，其中 `courses[i] = [durationi, lastDayi]` 表示第 `i` 门课将会 **持续** 上 `durationi` 天课，并且必须在不晚于 `lastDayi` 的时候完成。

你的学期从第 `1` 天开始。且不能同时修读两门及两门以上的课程。

返回你最多可以修读的课程数目。

**示例 1：**

```
输入：courses = [[100, 200], [200, 1300], [1000, 1250], [2000, 3200]]
输出：3
解释：
这里一共有 4 门课程，但是你最多可以修 3 门：
首先，修第 1 门课，耗费 100 天，在第 100 天完成，在第 101 天开始下门课。
第二，修第 3 门课，耗费 1000 天，在第 1100 天完成，在第 1101 天开始下门课程。
第三，修第 2 门课，耗时 200 天，在第 1300 天完成。
第 4 门课现在不能修，因为将会在第 3300 天完成它，这已经超出了关闭日期。
```

**示例 2：**

```
输入：courses = [[1,2]]
输出：1
```

**示例 3：**

```
输入：courses = [[3,2],[4,3]]
输出：0
```

**提示:**

- `1 <= courses.length <= 104`
- `1 <= durationi, lastDayi <= 104`

## English Statement

There are `n` different online courses numbered from `1` to `n`. You are given an array `courses` where `courses[i] = [durationi, lastDayi]` indicate that the `ith` course should be taken **continuously** for `durationi` days and must be finished before or on `lastDayi`.

You will start on the `1st` day and you cannot take two or more courses simultaneously.

Return *the maximum number of courses that you can take*.

**Example 1:**

```
Input: courses = [[100,200],[200,1300],[1000,1250],[2000,3200]]
Output: 3
Explanation: 
There are totally 4 courses, but you can take 3 courses at most:
First, take the 1st course, it costs 100 days so you will finish it on the 100th day, and ready to take the next course on the 101st day.
Second, take the 3rd course, it costs 1000 days so you will finish it on the 1100th day, and ready to take the next course on the 1101st day. 
Third, take the 2nd course, it costs 200 days so you will finish it on the 1300th day. 
The 4th course cannot be taken now, since you will finish it on the 3300th day, which exceeds the closed date.
```

**Example 2:**

```
Input: courses = [[1,2]]
Output: 1
```

**Example 3:**

```
Input: courses = [[3,2],[4,3]]
Output: 0
```

**Constraints:**

- `1 <= courses.length <= 104`
- `1 <= durationi, lastDayi <= 104`

## Hints

- During iteration, say I want to add the current course, currentTotalTime being total time of all courses taken till now, but adding the current course might exceed my deadline or it doesn’t. 1. If it doesn’t, then I have added one new course. Increment the currentTotalTime with duration of current course.
- 2. If it exceeds deadline, I can swap current course with current courses that has biggest duration. \* No harm done and I might have just reduced the currentTotalTime, right?  \* What preprocessing do I need to do on my course processing order so that this swap is always legal?

## Similar Questions

- [课程表](https://leetcode.cn/problems/course-schedule/) (Medium)
- [课程表 II](https://leetcode.cn/problems/course-schedule-ii/) (Medium)
- [并行课程 III](https://leetcode.cn/problems/parallel-courses-iii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def scheduleCourse(self, courses: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int scheduleCourse(vector<vector<int>>& courses) {
        
    }
};
```
