---
id: "3894"
slug: "traffic-signal-color"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","string","simulation"]
ac_rate: 83.01008533747091
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/traffic-signal-color/"
leetcode_com_url: "https://leetcode.com/problems/traffic-signal-color/"
---

# 3894. 交通信号灯的颜色 / Traffic Signal Color

## 中文题目

给你一个整数 `timer`，表示交通信号灯上的剩余时间（以秒为单位）。

信号灯遵循以下规则：

- 如果 `timer == 0`，信号灯为 `"Green"`
- 如果 `timer == 30`，信号灯为 `"Orange"`
- 如果 `30 < timer <= 90`，信号灯为 `"Red"`

返回信号灯的当前状态。如果均不满足上述条件，返回 `"Invalid"`。

**示例 1：**

**输入：** timer = 60

**输出：** "Red"

**解释：**

因为 `timer = 60`，且 `30 < timer <= 90`，所以答案是 `"Red"`。

**示例 2：**

**输入：** timer = 5

**输出：** "Invalid"

**解释：**

因为 `timer = 5`，不满足任何给定的条件，所以答案是 `"Invalid"`。

**提示：**

- `0 <= timer <= 1000`

## English Statement

You are given an integer `timer` representing the remaining time (in seconds) on a traffic signal.

The signal follows these rules:

- If `timer == 0`, the signal is `"Green"`
- If `timer == 30`, the signal is `"Orange"`
- If `30 < timer <= 90`, the signal is `"Red"`

Return the current state of the signal. If none of the above conditions are met, return `"Invalid"`.

**Example 1:**

**Input:** timer = 60

**Output:** "Red"

**Explanation:**

Since `timer = 60`, and `30 < timer <= 90`, the answer is `"Red"`.

**Example 2:**

**Input:** timer = 5

**Output:** "Invalid"

**Explanation:**

Since `timer = 5`, it does not satisfy any of the given conditions, the answer is `"Invalid"`.

**Constraints:**

- `0 <= timer <= 1000`

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def trafficSignal(self, timer: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string trafficSignal(int timer) {
        
    }
};
```
