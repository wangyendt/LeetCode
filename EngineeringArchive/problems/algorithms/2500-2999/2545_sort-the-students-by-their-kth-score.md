---
id: "2545"
slug: "sort-the-students-by-their-kth-score"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","matrix","sorting"]
ac_rate: 88.23484267075979
likes: 47
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sort-the-students-by-their-kth-score/"
leetcode_com_url: "https://leetcode.com/problems/sort-the-students-by-their-kth-score/"
---

# 2545. 根据第 K 场考试的分数排序 / Sort the Students by Their Kth Score

## 中文题目

班里有 `m` 位学生，共计划组织 `n` 场考试。给你一个下标从 **0** 开始、大小为 `m x n` 的整数矩阵 `score` ，其中每一行对应一位学生，而 `score[i][j]` 表示第 `i` 位学生在第 `j` 场考试取得的分数。矩阵 `score` 包含的整数 **互不相同** 。

另给你一个整数 `k` 。请你按第 `k` 场考试分数从高到低完成对这些学生（矩阵中的行）的排序。

返回排序后的矩阵。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/11/30/example1.png)

```
输入：score = [[10,6,9,1],[7,5,11,2],[4,8,3,15]], k = 2
输出：[[7,5,11,2],[10,6,9,1],[4,8,3,15]]
解释：在上图中，S 表示学生，E 表示考试。
- 下标为 1 的学生在第 2 场考试取得的分数为 11 ，这是考试的最高分，所以 TA 需要排在第一。
- 下标为 0 的学生在第 2 场考试取得的分数为 9 ，这是考试的第二高分，所以 TA 需要排在第二。
- 下标为 2 的学生在第 2 场考试取得的分数为 3 ，这是考试的最低分，所以 TA 需要排在第三。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/11/30/example2.png)

```
输入：score = [[3,4],[5,6]], k = 0
输出：[[5,6],[3,4]]
解释：在上图中，S 表示学生，E 表示考试。
- 下标为 1 的学生在第 0 场考试取得的分数为 5 ，这是考试的最高分，所以 TA 需要排在第一。
- 下标为 0 的学生在第 0 场考试取得的分数为 3 ，这是考试的最低分，所以 TA 需要排在第二。
```

**提示：**

- `m == score.length`
- `n == score[i].length`
- `1 <= m, n <= 250`
- `1 <= score[i][j] <= 105`
- `score` 由 **不同** 的整数组成
- `0 <= k < n`

## English Statement

There is a class with `m` students and `n` exams. You are given a **0-indexed** `m x n` integer matrix `score`, where each row represents one student and `score[i][j]` denotes the score the `ith` student got in the `jth` exam. The matrix `score` contains **distinct** integers only.

You are also given an integer `k`. Sort the students (i.e., the rows of the matrix) by their scores in the `kth` (**0-indexed**) exam from the highest to the lowest.

Return *the matrix after sorting it.*

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/11/30/example1.png)

```
Input: score = [[10,6,9,1],[7,5,11,2],[4,8,3,15]], k = 2
Output: [[7,5,11,2],[10,6,9,1],[4,8,3,15]]
Explanation: In the above diagram, S denotes the student, while E denotes the exam.
- The student with index 1 scored 11 in exam 2, which is the highest score, so they got first place.
- The student with index 0 scored 9 in exam 2, which is the second highest score, so they got second place.
- The student with index 2 scored 3 in exam 2, which is the lowest score, so they got third place.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/11/30/example2.png)

```
Input: score = [[3,4],[5,6]], k = 0
Output: [[5,6],[3,4]]
Explanation: In the above diagram, S denotes the student, while E denotes the exam.
- The student with index 1 scored 5 in exam 0, which is the highest score, so they got first place.
- The student with index 0 scored 3 in exam 0, which is the lowest score, so they got second place.
```

**Constraints:**

- `m == score.length`
- `n == score[i].length`
- `1 <= m, n <= 250`
- `1 <= score[i][j] <= 105`
- `score` consists of **distinct** integers.
- `0 <= k < n`

## Hints

- Find the row with the highest score in the kth exam and swap it with the first row.
- After fixing the first row, perform the same operation for the rest of the rows, and the matrix's rows will get sorted one by one.

## Similar Questions

- [安装栅栏](https://leetcode.cn/problems/erect-the-fence/) (Hard)
- [自定义字符串排序](https://leetcode.cn/problems/custom-sort-string/) (Medium)
- [按身高排序](https://leetcode.cn/problems/sort-the-people/) (Easy)
- [按严重性和可利用性排序威胁](https://leetcode.cn/problems/sort-threats-by-severity-and-exploitability/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def sortTheStudents(self, score: List[List[int]], k: int) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> sortTheStudents(vector<vector<int>>& score, int k) {
        
    }
};
```
