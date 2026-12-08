---
id: "3386"
slug: "button-with-longest-push-time"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 42.21499457926778
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/button-with-longest-push-time/"
leetcode_com_url: "https://leetcode.com/problems/button-with-longest-push-time/"
---

# 3386. 按下时间最长的按钮 / Button with Longest Push Time

## 中文题目

给你一个二维数组 `events`，表示孩子在键盘上按下一系列按钮触发的按钮事件。

每个 `events[i] = [indexi, timei]` 表示在时间 `timei` 时，按下了下标为 `indexi` 的按钮。

- 数组按照 `time` 的递增顺序**排序**。
- 按下一个按钮所需的时间是连续两次按钮按下的时间差。按下第一个按钮所需的时间就是其时间戳。

返回按下时间 **最长** 的按钮的 `index`。如果有多个按钮的按下时间相同，则返回 `index` 最小的按钮。

**示例 1：**

**输入：** events = \[\[1,2\],\[2,5\],\[3,9\],\[1,15\]\]

**输出：** 1

**解释：**

- 下标为 1 的按钮在时间 2 被按下。
- 下标为 2 的按钮在时间 5 被按下，因此按下时间为 `5 - 2 = 3`。
- 下标为 3 的按钮在时间 9 被按下，因此按下时间为 `9 - 5 = 4`。
- 下标为 1 的按钮再次在时间 15 被按下，因此按下时间为 `15 - 9 = 6`。

最终，下标为 1 的按钮按下时间最长，为 6。

**示例 2：**

**输入：** events = \[\[10,5\],\[1,7\]\]

**输出：** 10

**解释：**

- 下标为 10 的按钮在时间 5 被按下。
- 下标为 1 的按钮在时间 7 被按下，因此按下时间为 `7 - 5 = 2`。

最终，下标为 10 的按钮按下时间最长，为 5。

**提示：**

- `1 <= events.length <= 1000`
- `events[i] == [indexi, timei]`
- `1 <= indexi, timei <= 105`
- 输入保证数组 `events` 按照 `timei` 的递增顺序排序。

## English Statement

You are given a 2D array `events` which represents a sequence of events where a child pushes a series of buttons on a keyboard.

Each `events[i] = [indexi, timei]` indicates that the button at index `indexi` was pressed at time `timei`.

- The array is **sorted** in increasing order of `time`.
- The time taken to press a button is the difference in time between consecutive button presses. The time for the first button is simply the time at which it was pressed.

Return the `index` of the button that took the **longest** time to push. If multiple buttons have the same longest time, return the button with the **smallest** `index`.

**Example 1:**

**Input:** events = \[\[1,2\],\[2,5\],\[3,9\],\[1,15\]\]

**Output:** 1

**Explanation:**

- Button with index 1 is pressed at time 2.
- Button with index 2 is pressed at time 5, so it took `5 - 2 = 3` units of time.
- Button with index 3 is pressed at time 9, so it took `9 - 5 = 4` units of time.
- Button with index 1 is pressed again at time 15, so it took `15 - 9 = 6` units of time.

**Example 2:**

**Input:** events = \[\[10,5\],\[1,7\]\]

**Output:** 10

**Explanation:**

- Button with index 10 is pressed at time 5.
- Button with index 1 is pressed at time 7, so it took `7 - 5 = 2` units of time.

**Constraints:**

- `1 <= events.length <= 1000`
- `events[i] == [indexi, timei]`
- `1 <= indexi, timei <= 105`
- The input is generated such that `events` is sorted in increasing order of `timei`.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def buttonWithLongestTime(self, events: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int buttonWithLongestTime(vector<vector<int>>& events) {
        
    }
};
```
