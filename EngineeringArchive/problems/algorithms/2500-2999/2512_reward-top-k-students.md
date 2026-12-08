---
id: "2512"
slug: "reward-top-k-students"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","string","sorting","heap-priority-queue"]
ac_rate: 53.55812106774174
likes: 75
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/reward-top-k-students/"
leetcode_com_url: "https://leetcode.com/problems/reward-top-k-students/"
---

# 2512. 奖励最顶尖的 K 名学生 / Reward Top K Students

## 中文题目

给你两个字符串数组 `positive_feedback` 和 `negative_feedback` ，分别包含表示正面的和负面的词汇。**不会** 有单词同时是正面的和负面的。

一开始，每位学生分数为 `0` 。每个正面的单词会给学生的分数 **加** `3` 分，每个负面的词会给学生的分数 **减**  `1` 分。

给你 `n` 个学生的评语，用一个下标从 **0** 开始的字符串数组 `report` 和一个下标从 **0** 开始的整数数组 `student_id` 表示，其中 `student_id[i]` 表示这名学生的 ID ，这名学生的评语是 `report[i]` 。每名学生的 ID **互不相同**。

给你一个整数 `k` ，请你返回按照得分 **从高到低** 最顶尖的 `k` 名学生。如果有多名学生分数相同，ID 越小排名越前。

**示例 1：**

```
输入：positive_feedback = ["smart","brilliant","studious"], negative_feedback = ["not"], report = ["this student is studious","the student is smart"], student_id = [1,2], k = 2
输出：[1,2]
解释：
两名学生都有 1 个正面词汇，都得到 3 分，学生 1 的 ID 更小所以排名更前。
```

**示例 2：**

```
输入：positive_feedback = ["smart","brilliant","studious"], negative_feedback = ["not"], report = ["this student is not studious","the student is smart"], student_id = [1,2], k = 2
输出：[2,1]
解释：
- ID 为 1 的学生有 1 个正面词汇和 1 个负面词汇，所以得分为 3-1=2 分。
- ID 为 2 的学生有 1 个正面词汇，得分为 3 分。
学生 2 分数更高，所以返回 [2,1] 。
```

**提示：**

- `1 <= positive_feedback.length, negative_feedback.length <= 104`
- `1 <= positive_feedback[i].length, negative_feedback[j].length <= 100`
- `positive_feedback[i]` 和 `negative_feedback[j]` 都只包含小写英文字母。
- `positive_feedback` 和 `negative_feedback` 中不会有相同单词。
- `n == report.length == student_id.length`
- `1 <= n <= 104`
- `report[i]` 只包含小写英文字母和空格 `' '` 。
- `report[i]` 中连续单词之间有单个空格隔开。
- `1 <= report[i].length <= 100`
- `1 <= student_id[i] <= 109`
- `student_id[i]` 的值 **互不相同** 。
- `1 <= k <= n`

## English Statement

You are given two string arrays `positive_feedback` and `negative_feedback`, containing the words denoting positive and negative feedback, respectively. Note that **no** word is both positive and negative.

Initially every student has `0` points. Each positive word in a feedback report **increases** the points of a student by `3`, whereas each negative word **decreases** the points by `1`.

You are given `n` feedback reports, represented by a **0-indexed** string array `report` and a **0-indexed** integer array `student_id`, where `student_id[i]` represents the ID of the student who has received the feedback report `report[i]`. The ID of each student is **unique**.

Given an integer `k`, return *the top* `k` *students after ranking them in **non-increasing** order by their points*. In case more than one student has the same points, the one with the lower ID ranks higher.

**Example 1:**

```
Input: positive_feedback = ["smart","brilliant","studious"], negative_feedback = ["not"], report = ["this student is studious","the student is smart"], student_id = [1,2], k = 2
Output: [1,2]
Explanation: 
Both the students have 1 positive feedback and 3 points but since student 1 has a lower ID he ranks higher.
```

**Example 2:**

```
Input: positive_feedback = ["smart","brilliant","studious"], negative_feedback = ["not"], report = ["this student is not studious","the student is smart"], student_id = [1,2], k = 2
Output: [2,1]
Explanation: 
- The student with ID 1 has 1 positive feedback and 1 negative feedback, so he has 3-1=2 points. 
- The student with ID 2 has 1 positive feedback, so he has 3 points. 
Since student 2 has more points, [2,1] is returned.
```

**Constraints:**

- `1 <= positive_feedback.length, negative_feedback.length <= 104`
- `1 <= positive_feedback[i].length, negative_feedback[j].length <= 100`
- Both `positive_feedback[i]` and `negative_feedback[j]` consists of lowercase English letters.
- No word is present in both `positive_feedback` and `negative_feedback`.
- `n == report.length == student_id.length`
- `1 <= n <= 104`
- `report[i]` consists of lowercase English letters and spaces `' '`.
- There is a single space between consecutive words of `report[i]`.
- `1 <= report[i].length <= 100`
- `1 <= student_id[i] <= 109`
- All the values of `student_id[i]` are **unique**.
- `1 <= k <= n`

## Hints

- Hash the positive and negative feedback words separately.
- Calculate the points for each student’s feedback.
- Sort the students accordingly to find the top *k* among them.

## Similar Questions

- [根据身高重建队列](https://leetcode.cn/problems/queue-reconstruction-by-height/) (Medium)
- [价格范围内最高排名的 K 样物品](https://leetcode.cn/problems/k-highest-ranked-items-within-a-price-range/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def topStudents(self, positive_feedback: list[str], negative_feedback: list[str], report: list[str], student_id: list[int], k: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> topStudents(vector<string>& positive_feedback, vector<string>& negative_feedback, vector<string>& report, vector<int>& student_id, int k) {
        
    }
};
```
