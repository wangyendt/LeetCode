---
id: "2224"
slug: "minimum-number-of-operations-to-convert-time"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","string"]
ac_rate: 70.2283748497534
likes: 18
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-operations-to-convert-time/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-operations-to-convert-time/"
---

# 2224. 转化时间需要的最少操作数 / Minimum Number of Operations to Convert Time

## 中文题目

给你两个字符串 `current` 和 `correct` ，表示两个 **24 小时制时间** 。

**24 小时制时间** 按 `"HH:MM"` 进行格式化，其中 `HH` 在 `00` 和 `23` 之间，而 `MM` 在 `00` 和 `59` 之间。最早的 24 小时制时间为 `00:00` ，最晚的是 `23:59` 。

在一步操作中，你可以将 `current` 这个时间增加 `1`、`5`、`15` 或 `60` 分钟。你可以执行这一操作 **任意** 次数。

返回将 `current` 转化为 `correct` 需要的 **最少操作数** 。

**示例 1：**

```
输入：current = "02:30", correct = "04:35"
输出：3
解释：
可以按下述 3 步操作将 current 转换为 correct ：
- 为 current 加 60 分钟，current 变为 "03:30" 。
- 为 current 加 60 分钟，current 变为 "04:30" 。 
- 为 current 加 5 分钟，current 变为 "04:35" 。
可以证明，无法用少于 3 步操作将 current 转化为 correct 。
```

**示例 2：**

```
输入：current = "11:00", correct = "11:01"
输出：1
解释：只需要为 current 加一分钟，所以最小操作数是 1 。
```

**提示：**

- `current` 和 `correct` 都符合 `"HH:MM"` 格式
- `current <= correct`

## English Statement

You are given two strings `current` and `correct` representing two **24-hour times**.

24-hour times are formatted as `"HH:MM"`, where `HH` is between `00` and `23`, and `MM` is between `00` and `59`. The earliest 24-hour time is `00:00`, and the latest is `23:59`.

In one operation you can increase the time `current` by `1`, `5`, `15`, or `60` minutes. You can perform this operation **any** number of times.

Return *the **minimum number of operations** needed to convert* `current` *to* `correct`.

**Example 1:**

```
Input: current = "02:30", correct = "04:35"
Output: 3
Explanation:
We can convert current to correct in 3 operations as follows:
- Add 60 minutes to current. current becomes "03:30".
- Add 60 minutes to current. current becomes "04:30".
- Add 5 minutes to current. current becomes "04:35".
It can be proven that it is not possible to convert current to correct in fewer than 3 operations.
```

**Example 2:**

```
Input: current = "11:00", correct = "11:01"
Output: 1
Explanation: We only have to add one minute to current, so the minimum number of operations needed is 1.
```

**Constraints:**

- `current` and `correct` are in the format `"HH:MM"`
- `current <= correct`

## Hints

- Convert the times to minutes.
- Use the operation with the biggest value possible at each step.

## Similar Questions

- [零钱兑换](https://leetcode.cn/problems/coin-change/) (Medium)
- [设计一个 ATM 机器](https://leetcode.cn/problems/design-an-atm-machine/) (Medium)
- [统计共同度过的日子数](https://leetcode.cn/problems/count-days-spent-together/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def convertTime(self, current: str, correct: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int convertTime(string current, string correct) {
        
    }
};
```
