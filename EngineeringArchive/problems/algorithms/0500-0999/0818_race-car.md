---
id: "818"
slug: "race-car"
difficulty: "Hard"
category: "Algorithms"
tags: ["dynamic-programming","a-search","heuristic-search"]
ac_rate: 46.87120626862377
likes: 187
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/race-car/"
leetcode_com_url: "https://leetcode.com/problems/race-car/"
---

# 818. 赛车 / Race Car

## 中文题目

你的赛车可以从位置 `0` 开始，并且速度为 `+1` ，在一条无限长的数轴上行驶。赛车也可以向负方向行驶。赛车可以按照由加速指令 `'A'` 和倒车指令 `'R'` 组成的指令序列自动行驶。

- 当收到指令 `'A'` 时，赛车这样行驶：

  - `position += speed`
  - `speed *= 2`
- 当收到指令 `'R'` 时，赛车这样行驶：

  - 如果速度为正数，那么`speed = -1`
  - 否则 `speed = 1`

  当前所处位置不变。

例如，在执行指令 `"AAR"` 后，赛车位置变化为 `0 --> 1 --> 3 --> 3` ，速度变化为 `1 --> 2 --> 4 --> -1` 。

给你一个目标位置 `target` ，返回能到达目标位置的最短指令序列的长度。

**示例 1：**

```
输入：target = 3
输出：2
解释：
最短指令序列是 "AA" 。
位置变化 0 --> 1 --> 3 。
```

**示例 2：**

```
输入：target = 6
输出：5
解释：
最短指令序列是 "AAARA" 。
位置变化 0 --> 1 --> 3 --> 7 --> 7 --> 6 。
```

**提示：**

- `1 <= target <= 104`

## English Statement

Your car starts at position `0` and speed `+1` on an infinite number line. Your car can go into negative positions. Your car drives automatically according to a sequence of instructions `'A'` (accelerate) and `'R'` (reverse):

- When you get an instruction `'A'`, your car does the following:

  - `position += speed`
  - `speed *= 2`
- When you get an instruction `'R'`, your car does the following:

  - If your speed is positive then `speed = -1`
  - otherwise `speed = 1`

  Your position stays the same.

For example, after commands `"AAR"`, your car goes to positions `0 --> 1 --> 3 --> 3`, and your speed goes to `1 --> 2 --> 4 --> -1`.

Given a target position `target`, return *the length of the shortest sequence of instructions to get there*.

**Example 1:**

```
Input: target = 3
Output: 2
Explanation: 
The shortest instruction sequence is "AA".
Your position goes from 0 --> 1 --> 3.
```

**Example 2:**

```
Input: target = 6
Output: 5
Explanation: 
The shortest instruction sequence is "AAARA".
Your position goes from 0 --> 1 --> 3 --> 7 --> 7 --> 6.
```

**Constraints:**

- `1 <= target <= 104`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def racecar(self, target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int racecar(int target) {
        
    }
};
```
