---
id: "1344"
slug: "angle-between-hands-of-a-clock"
difficulty: "Medium"
category: "Algorithms"
tags: ["math"]
ac_rate: 65.18735726167988
likes: 75
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/angle-between-hands-of-a-clock/"
leetcode_com_url: "https://leetcode.com/problems/angle-between-hands-of-a-clock/"
---

# 1344. 时钟指针的夹角 / Angle Between Hands of a Clock

## 中文题目

给你两个数 `hour` 和 `minutes` 。请你返回在时钟上，由给定时间的时针和分针组成的较小角的角度（60 单位制）。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/02/08/sample_1_1673.png)

```
输入：hour = 12, minutes = 30
输出：165
```

**示例 2：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/02/08/sample_2_1673.png)

```
输入：hour = 3, minutes = 30
输出；75
```

**示例 3：**

**![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/02/08/sample_3_1673.png)**

```
输入：hour = 3, minutes = 15
输出：7.5
```

**示例 4：**

```
输入：hour = 4, minutes = 50
输出：155
```

**示例 5：**

```
输入：hour = 12, minutes = 0
输出：0
```

**提示：**

- `1 <= hour <= 12`
- `0 <= minutes <= 59`
- 与标准答案误差在 `10^-5` 以内的结果都被视为正确结果。

## English Statement

Given two numbers, `hour` and `minutes`, return *the smaller angle (in degrees) formed between the* `hour` *and the* `minute` *hand*.

Answers within `10-5` of the actual value will be accepted as correct.

**Example 1:**

![](https://assets.leetcode.com/uploads/2019/12/26/sample_1_1673.png)

```
Input: hour = 12, minutes = 30
Output: 165
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2019/12/26/sample_2_1673.png)

```
Input: hour = 3, minutes = 30
Output: 75
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2019/12/26/sample_3_1673.png)

```
Input: hour = 3, minutes = 15
Output: 7.5
```

**Constraints:**

- `1 <= hour <= 12`
- `0 <= minutes <= 59`

## Hints

- The tricky part is determining how the minute hand affects the position of the hour hand.
- Calculate the angles separately then find the difference.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def angleClock(self, hour: int, minutes: int) -> float:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    double angleClock(int hour, int minutes) {
        
    }
};
```
