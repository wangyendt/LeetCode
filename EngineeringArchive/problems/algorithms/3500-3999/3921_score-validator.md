---
id: "3921"
slug: "score-validator"
difficulty: "Easy"
category: "Algorithms"
tags: []
ac_rate: 82.32779097387173
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/score-validator/"
leetcode_com_url: "https://leetcode.com/problems/score-validator/"
---

# 3921. 分数验证器 / Score Validator

## 中文题目

给你一个字符串数组 `events`。

一开始，`score = 0` 且 `counter = 0`。`events` 中的每个元素为以下之一：

- `"0"`, `"1"`, `"2"`, `"3"`, `"4"`, `"6"`：将该值加到总得分中。
- `"W"`：计数器加 1。不增加得分。
- `"WD"`：总得分加 1。
- `"NB"`：总得分加 1。

从左到右处理数组。当满足以下任一条件时停止处理：

- `events` 中的所有元素都已处理完毕，或
- 计数器变为 10。

返回一个整数数组 `[score, counter]`，其中：

- `score` 是最终的总得分。
- `counter` 是最终的计数器值。

**示例 1：**

**输入：** events = \["1","4","W","6","WD"\]

**输出：** \[12,1\]

**解释：**

| 事件 | 得分 | 计数器 |
| --- | --- | --- |
| `"1"` | 1 | 0 |
| `"4"` | 5 | 0 |
| `"W"` | 5 | 1 |
| `"6"` | 11 | 1 |
| `"WD"` | 12 | 1 |

最终结果：`[12, 1]`。

**示例 2：**

**输入：** events = \["WD","NB","0","4","4"\]

**输出：** \[10,0\]

**解释：**

| 事件 | 得分 | 计数器 |
| --- | --- | --- |
| `"WD"` | 1 | 0 |
| `"NB"` | 2 | 0 |
| `"0"` | 2 | 0 |
| `"4"` | 6 | 0 |
| `"4"` | 10 | 0 |

最终结果：`[10, 0]`。

**示例 3：**

**输入：** events = \["W","W","W","W","W","W","W","W","W","W","W"\]

**输出：** \[0,10\]

**解释：**

出现 10 次 `"W"` 后，计数器达到 10，因此停止处理。剩余的事件将被忽略。

**提示：**

- `1 <= events.length <= 1000`
- `events[i]` 是 `"0"`、`"1"`、`"2"`、`"3"`、`"4"`、`"6"`、`"W"`、`"WD"` 或 `"NB"` 之一。

## English Statement

You are given a string array `events`.

Initially, `score = 0` and `counter = 0`. Each element in `events` is one of the following:

- `"0"`, `"1"`, `"2"`, `"3"`, `"4"`, `"6"`: Add that value to the total score.
- `"W"`: Increase the counter by 1. No score is added.
- `"WD"`: Add 1 to the total score.
- `"NB"`: Add 1 to the total score.

Process the array from left to right. Stop processing when either:

- All elements in `events` have been processed, or
- The counter becomes 10.

Return an integer array `[score, counter]`, where:

- `score` is the final total score.
- `counter` is the final counter value.

**Example 1:**

**Input:** events = \["1","4","W","6","WD"\]

**Output:** \[12,1\]

**Explanation:**

| Event | Score | Counter |
| --- | --- | --- |
| `"1"` | 1 | 0 |
| `"4"` | 5 | 0 |
| `"W"` | 5 | 1 |
| `"6"` | 11 | 1 |
| `"WD"` | 12 | 1 |

Final result: `[12, 1]`.

**Example 2:**

**Input:** events = \["WD","NB","0","4","4"\]

**Output:** \[10,0\]

**Explanation:**

| Event | Score | Counter |
| --- | --- | --- |
| `"WD"` | 1 | 0 |
| `"NB"` | 2 | 0 |
| `"0"` | 2 | 0 |
| `"4"` | 6 | 0 |
| `"4"` | 10 | 0 |

Final result: `[10, 0]`.

**Example 3:**

**Input:** events = \["W","W","W","W","W","W","W","W","W","W","W"\]

**Output:** \[0,10\]

**Explanation:**

After 10 occurrences of `"W"`, the counter reaches 10, so processing stops. The remaining events are ignored.

**Constraints:**

- `1 <= events.length <= 1000`
- `events[i]` is one of `"0"`, `"1"`, `"2"`, `"3"`, `"4"`, `"6"`, `"W"`, `"WD"`, or `"NB"`.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def scoreValidator(self, events: list[str]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> scoreValidator(vector<string>& events) {
        
    }
};
```
