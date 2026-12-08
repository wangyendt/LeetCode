---
id: "3709"
slug: "design-exam-scores-tracker"
difficulty: "Medium"
category: "Algorithms"
tags: ["design","array","binary-search","prefix-sum"]
ac_rate: 56.35427760028399
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/design-exam-scores-tracker/"
leetcode_com_url: "https://leetcode.com/problems/design-exam-scores-tracker/"
---

# 3709. 设计考试分数记录器 / Design Exam Scores Tracker

## 中文题目

Alice 经常参加考试，并希望跟踪她的分数以及计算特定时间段内的总分数。

请实现 `ExamTracker` 类：

- `ExamTracker()`: 初始化 `ExamTracker` 对象。
- `void record(int time, int score)`: Alice 在时间 `time` 参加了一次新考试，获得了分数 `score`。
- `long long totalScore(int startTime, int endTime)`: 返回一个整数，表示 Alice 在 `startTime` 和 `endTime`（两者都包含）之间参加的所有考试的 **总** 分数。如果在指定时间间隔内 Alice 没有参加任何考试，则返回 0。

保证函数调用是按时间顺序进行的。即，

- 对 `record()` 的调用将按照 **严格递增** 的 `time` 进行。
- Alice 永远不会查询需要未来信息的总分数。也就是说，如果最近一次 `record()` 调用中的 `time = t`，那么 `totalScore()` 总是满足 `startTime <= endTime <= t` 。

**示例 1:**

**输入:**  
 \["ExamTracker", "record", "totalScore", "record", "totalScore", "totalScore", "totalScore", "totalScore"\]  
 \[\[\], \[1, 98\], \[1, 1\], \[5, 99\], \[1, 3\], \[1, 5\], \[3, 4\], \[2, 5\]\]

**输出:**  
 \[null, null, 98, null, 98, 197, 0, 99\]

**解释**

ExamTracker examTracker = new ExamTracker();  
 examTracker.record(1, 98); // Alice 在时间 1 参加了一次新考试，获得了 98 分。  
 examTracker.totalScore(1, 1); // 在时间 1 和时间 1 之间，Alice 参加了 1 次考试，时间为 1，得分为 98。总分是 98。  
 examTracker.record(5, 99); // Alice 在时间 5 参加了一次新考试，获得了 99 分。  
 examTracker.totalScore(1, 3); // 在时间 1 和时间 3 之间，Alice 参加了 1 次考试，时间为 1，得分为 98。总分是 98。  
 examTracker.totalScore(1, 5); // 在时间 1 和时间 5 之间，Alice 参加了 2 次考试，时间分别为 1 和 5，得分分别为 98 和 99。总分是 `98 + 99 = 197`。  
 examTracker.totalScore(3, 4); // 在时间 3 和时间 4 之间，Alice 没有参加任何考试。因此，答案是 0。  
 examTracker.totalScore(2, 5); // 在时间 2 和时间 5 之间，Alice 参加了 1 次考试，时间为 5，得分为 99。总分是 99。

**提示:**

- `1 <= time <= 109`
- `1 <= score <= 109`
- `1 <= startTime <= endTime <= t`，其中 `t` 是最近一次调用 `record()` 时的 `time` 值。
- 对 `record()` 的调用将以 **严格递增** 的 `time` 进行。
- 在 `ExamTracker()` 之后，第一个函数调用总是 `record()`。
- 对 `record()` 和 `totalScore()` 的总调用次数最多为 `105` 次。

## English Statement

Alice frequently takes exams and wants to track her scores and calculate the total scores over specific time periods.

Implement the `ExamTracker` class:

- `ExamTracker()`: Initializes the `ExamTracker` object.
- `void record(int time, int score)`: Alice takes a new exam at time `time` and achieves the score `score`.
- `long long totalScore(int startTime, int endTime)`: Returns an integer that represents the **total** score of all exams taken by Alice between `startTime` and `endTime` (inclusive). If there are no recorded exams taken by Alice within the specified time interval, return 0.

It is guaranteed that the function calls are made in chronological order. That is,

- Calls to `record()` will be made with **strictly increasing** `time`.
- Alice will never ask for total scores that require information from the future. That is, if the latest `record()` is called with `time = t`, then `totalScore()` will always be called with `startTime <= endTime <= t`.

**Example 1:**

**Input:**  
 \["ExamTracker", "record", "totalScore", "record", "totalScore", "totalScore", "totalScore", "totalScore"\]  
 \[\[\], \[1, 98\], \[1, 1\], \[5, 99\], \[1, 3\], \[1, 5\], \[3, 4\], \[2, 5\]\]

**Output:**  
 \[null, null, 98, null, 98, 197, 0, 99\]

**Explanation**

ExamTracker examTracker = new ExamTracker();  
 examTracker.record(1, 98); // Alice takes a new exam at time 1, scoring 98.  
 examTracker.totalScore(1, 1); // Between time 1 and time 1, Alice took 1 exam at time 1, scoring 98. The total score is 98.  
 examTracker.record(5, 99); // Alice takes a new exam at time 5, scoring 99.  
 examTracker.totalScore(1, 3); // Between time 1 and time 3, Alice took 1 exam at time 1, scoring 98. The total score is 98.  
 examTracker.totalScore(1, 5); // Between time 1 and time 5, Alice took 2 exams at time 1 and 5, scoring 98 and 99. The total score is `98 + 99 = 197`.  
 examTracker.totalScore(3, 4); // Alice did not take any exam between time 3 and time 4. Therefore, the answer is 0.  
 examTracker.totalScore(2, 5); // Between time 2 and time 5, Alice took 1 exam at time 5, scoring 99. The total score is 99.

**Constraints:**

- `1 <= time <= 109`
- `1 <= score <= 109`
- `1 <= startTime <= endTime <= t`, where `t` is the value of `time` from the most recent call of `record()`.
- Calls of `record()` will be made with **strictly increasing** `time`.
- After `ExamTracker()`, the first function call will always be `record()`.
- At most `105` calls will be made in total to `record()` and `totalScore()`.

## Hints

- Maintain two arrays: `times` (append each `time`) and `prefix` where `prefix[i]` is sum of scores up to index `i`.
- Use binary search to find indices: `l = lower_bound(times, startTime)` and `r = upper_bound(times, endTime) - 1`.
- If `l > r` there are no exams, so return `0`; otherwise compute total using the `prefix`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class ExamTracker:

    def __init__(self):
        

    def record(self, time: int, score: int) -> None:
        

    def totalScore(self, startTime: int, endTime: int) -> int:
        


# Your ExamTracker object will be instantiated and called as such:
# obj = ExamTracker()
# obj.record(time,score)
# param_2 = obj.totalScore(startTime,endTime)
```

## C++ Starter Code

```cpp
class ExamTracker {
public:
    ExamTracker() {
        
    }
    
    void record(int time, int score) {
        
    }
    
    long long totalScore(int startTime, int endTime) {
        
    }
};

/**
 * Your ExamTracker object will be instantiated and called as such:
 * ExamTracker* obj = new ExamTracker();
 * obj->record(time,score);
 * long long param_2 = obj->totalScore(startTime,endTime);
 */
```
