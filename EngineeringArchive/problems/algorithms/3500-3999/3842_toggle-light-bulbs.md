---
id: "3842"
slug: "toggle-light-bulbs"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","sorting","simulation"]
ac_rate: 80.39114770972722
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/toggle-light-bulbs/"
leetcode_com_url: "https://leetcode.com/problems/toggle-light-bulbs/"
---

# 3842. 切换打开灯泡 / Toggle Light Bulbs

## 中文题目

给你一个整数数组 `bulbs`，其中每个元素的取值范围为 1 到 100。

有 100 个电灯泡，按从 1 到 100 编号，初始时所有灯泡均为关闭状态。

对于数组 `bulbs` 中的每一个元素 `bulbs[i]`，执行以下操作：

- 如果第 `bulbs[i]` 个灯泡当前是关闭状态，将其打开。
- 如果第 `bulbs[i]` 个灯泡当前是打开状态，将其关闭。

返回一个整数列表，表示最终处于打开状态的灯泡编号，**按升序排列**。如果没有灯泡是打开的，返回一个空列表。

**示例 1：**

**输入：** bulbs = \[10,30,20,10\]

**输出：** \[20,30\]

**解释：**

- 第 `bulbs[0] = 10` 个灯泡当前是关闭状态，将其打开。
- 第 `bulbs[1] = 30` 个灯泡当前是关闭状态，将其打开。
- 第 `bulbs[2] = 20` 个灯泡当前是关闭状态，将其打开。
- 第 `bulbs[3] = 10` 个灯泡当前是打开状态，将其关闭。
- 最终，第 20 个和第 30 个灯泡处于打开状态。

**示例 2：**

**输入：** bulbs = \[100,100\]

**输出：** \[\]

**解释：**

- 第 `bulbs[0] = 100` 个灯泡当前是关闭状态，将其打开。
- 第 `bulbs[1] = 100` 个灯泡当前是打开状态，将其关闭。
- 最终，没有灯泡处于打开状态。

**提示：**

- `1 <= bulbs.length <= 100`
- `1 <= bulbs[i] <= 100`

## English Statement

You are given an array `bulbs` of integers between 1 and 100.

There are 100 light bulbs numbered from 1 to 100. All of them are switched off initially.

For each element `bulbs[i]` in the array `bulbs`:

- If the `bulbs[i]th` light bulb is currently off, switch it on.
- Otherwise, switch it off.

Return the list of integers denoting the light bulbs that are on in the end, **sorted** in **ascending** order. If no bulb is on, return an empty list.

**Example 1:**

**Input:** bulbs = \[10,30,20,10\]

**Output:** \[20,30\]

**Explanation:**

- The `bulbs[0] = 10th` light bulb is currently off. We switch it on.
- The `bulbs[1] = 30th` light bulb is currently off. We switch it on.
- The `bulbs[2] = 20th` light bulb is currently off. We switch it on.
- The `bulbs[3] = 10th` light bulb is currently on. We switch it off.
- In the end, the 20<sup>th</sup> and the 30<sup>th</sup> light bulbs are on.

**Example 2:**

**Input:** bulbs = \[100,100\]

**Output:** \[\]

**Explanation:**

- The `bulbs[0] = 100th` light bulb is currently off. We switch it on.
- The `bulbs[1] = 100th` light bulb is currently on. We switch it off.
- In the end, no light bulb is on.

**Constraints:**

- `1 <= bulbs.length <= 100`
- `1 <= bulbs[i] <= 100`

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) {
        
    }
};
```
