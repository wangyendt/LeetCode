---
id: "3986"
slug: "number-of-elapsed-seconds-between-two-times"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","string"]
ac_rate: 83.79970544918999
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-elapsed-seconds-between-two-times/"
leetcode_com_url: "https://leetcode.com/problems/number-of-elapsed-seconds-between-two-times/"
---

# 3986. 统计起止时间经过的秒数 / Number of Elapsed Seconds Between Two Times

## 中文题目

给你两个有效时间 `startTime` 和 `endTime`，它们均以字符串形式表示，格式为 `"HH:MM:SS"`。

返回从 `startTime` 到 `endTime` 经过的秒数（包含两个端点）。

**示例 1：**

**输入：** startTime = "01:00:00", endTime = "01:00:25"

**输出：** 25

**解释：**

`endTime` 比 `startTime` 晚 25 秒。

**示例 2：**

**输入：** startTime = "12:34:56", endTime = "13:00:00"

**输出：** 1504

**解释：**

`endTime` 比 `startTime` 晚 25 分 4 秒，共计 1504 秒。

**提示：**

- `startTime.length == 8`
- `endTime.length == 8`
- `startTime` 和 `endTime` 均为格式 `"HH:MM:SS"` 的有效时间
- `00 <= HH <= 23`
- `00 <= MM <= 59`
- `00 <= SS <= 59`
- `endTime` 不早于 `startTime`

## English Statement

You are given two valid times `startTime` and `endTime`, each represented as a string in the format `"HH:MM:SS"`.

Return the number of seconds that have elapsed from `startTime` to `endTime`.

**Example 1:**

**Input:** startTime = "01:00:00", endTime = "01:00:25"

**Output:** 25

**Explanation:**

`endTime` is 25 seconds ahead of `startTime`.

**Example 2:**

**Input:** startTime = "12:34:56", endTime = "13:00:00"

**Output:** 1504

**Explanation:**

`endTime` is 25 minutes and 4 seconds ahead of `startTime`, which equals 1504 seconds.

**Constraints:**

- `startTime.length == 8`
- `endTime.length == 8`
- `startTime` and `endTime` are valid times in the format `"HH:MM:SS"`
- `00 <= HH <= 23`
- `00 <= MM <= 59`
- `00 <= SS <= 59`
- `endTime` is not earlier than `startTime`

## Hints

- Convert each time into the total number of seconds since `00:00:00`.
- The answer is the difference between the two converted values.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int secondsBetweenTimes(string startTime, string endTime) {
        
    }
};
```
