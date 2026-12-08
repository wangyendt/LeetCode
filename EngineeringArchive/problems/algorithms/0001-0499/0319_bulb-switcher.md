---
id: "319"
slug: "bulb-switcher"
difficulty: "Medium"
category: "Algorithms"
tags: ["brainteaser","math"]
ac_rate: 58.15204481191715
likes: 411
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/bulb-switcher/"
leetcode_com_url: "https://leetcode.com/problems/bulb-switcher/"
---

# 319. 灯泡开关 / Bulb Switcher

## 中文题目

初始时有 `n` 个灯泡处于关闭状态。第一轮，你将会打开所有灯泡。接下来的第二轮，你将会每两个灯泡关闭第二个。

第三轮，你每三个灯泡就切换第三个灯泡的开关（即，打开变关闭，关闭变打开）。第 `i` 轮，你每 `i` 个灯泡就切换第 `i` 个灯泡的开关。直到第 `n` 轮，你只需要切换最后一个灯泡的开关。

找出并返回 `n` 轮后有多少个亮着的灯泡。

**示例 1：**

![](https://assets.leetcode.com/uploads/2020/11/05/bulb.jpg)

```
输入：n = 3
输出：1 
解释：
初始时, 灯泡状态 [关闭, 关闭, 关闭].
第一轮后, 灯泡状态 [开启, 开启, 开启].
第二轮后, 灯泡状态 [开启, 关闭, 开启].
第三轮后, 灯泡状态 [开启, 关闭, 关闭]. 

你应该返回 1，因为只有一个灯泡还亮着。
```

**示例 2：**

```
输入：n = 0
输出：0
```

**示例 3：**

```
输入：n = 1
输出：1
```

**提示：**

- `0 <= n <= 109`

## English Statement

There are `n` bulbs that are initially off. You first turn on all the bulbs, then you turn off every second bulb.

On the third round, you toggle every third bulb (turning on if it's off or turning off if it's on). For the `ith` round, you toggle every `i` bulb. For the `nth` round, you only toggle the last bulb.

Return *the number of bulbs that are on after `n` rounds*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/11/05/bulb.jpg)

```
Input: n = 3
Output: 1
Explanation: At first, the three bulbs are [off, off, off].
After the first round, the three bulbs are [on, on, on].
After the second round, the three bulbs are [on, off, on].
After the third round, the three bulbs are [on, off, off]. 
So you should return 1 because there is only one bulb is on.
```

**Example 2:**

```
Input: n = 0
Output: 0
```

**Example 3:**

```
Input: n = 1
Output: 1
```

**Constraints:**

- `0 <= n <= 109`

## Hints

_No hints available._

## Similar Questions

- [灯泡开关 Ⅱ](https://leetcode.cn/problems/bulb-switcher-ii/) (Medium)
- [K 连续位的最小翻转次数](https://leetcode.cn/problems/minimum-number-of-k-consecutive-bit-flips/) (Hard)
- [二进制字符串前缀一致的次数](https://leetcode.cn/problems/number-of-times-binary-string-is-prefix-aligned/) (Medium)
- [找出中枢整数](https://leetcode.cn/problems/find-the-pivot-integer/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def bulbSwitch(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int bulbSwitch(int n) {
        
    }
};
```
