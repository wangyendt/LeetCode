---
id: "2139"
slug: "minimum-moves-to-reach-target-score"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","math"]
ac_rate: 54.14402759810263
likes: 38
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-moves-to-reach-target-score/"
leetcode_com_url: "https://leetcode.com/problems/minimum-moves-to-reach-target-score/"
---

# 2139. 得到目标值的最少行动次数 / Minimum Moves to Reach Target Score

## 中文题目

你正在玩一个整数游戏。从整数 `1` 开始，期望得到整数 `target` 。

在一次行动中，你可以做下述两种操作之一：

- **递增**，将当前整数的值加 1（即， `x = x + 1`）。
- **加倍**，使当前整数的值翻倍（即，`x = 2 * x`）。

在整个游戏过程中，你可以使用 **递增** 操作 **任意** 次数。但是只能使用 **加倍** 操作 **至多** `maxDoubles` 次。

给你两个整数 `target` 和 `maxDoubles` ，返回从 1 开始得到 `target` 需要的最少行动次数。

**示例 1：**

```
输入：target = 5, maxDoubles = 0
输出：4
解释：一直递增 1 直到得到 target 。
```

**示例 2：**

```
输入：target = 19, maxDoubles = 2
输出：7
解释：最初，x = 1 。
递增 3 次，x = 4 。
加倍 1 次，x = 8 。
递增 1 次，x = 9 。
加倍 1 次，x = 18 。
递增 1 次，x = 19 。
```

**示例 3：**

```
输入：target = 10, maxDoubles = 4
输出：4
解释：
最初，x = 1 。 
递增 1 次，x = 2 。 
加倍 1 次，x = 4 。 
递增 1 次，x = 5 。 
加倍 1 次，x = 10 。 
```

**提示：**

- `1 <= target <= 109`
- `0 <= maxDoubles <= 100`

## English Statement

You are playing a game with integers. You start with the integer `1` and you want to reach the integer `target`.

In one move, you can either:

- **Increment** the current integer by one (i.e., `x = x + 1`).
- **Double** the current integer (i.e., `x = 2 * x`).

You can use the **increment** operation **any** number of times, however, you can only use the **double** operation **at most** `maxDoubles` times.

Given the two integers `target` and `maxDoubles`, return *the minimum number of moves needed to reach* `target` *starting with* `1`.

**Example 1:**

```
Input: target = 5, maxDoubles = 0
Output: 4
Explanation: Keep incrementing by 1 until you reach target.
```

**Example 2:**

```
Input: target = 19, maxDoubles = 2
Output: 7
Explanation: Initially, x = 1
Increment 3 times so x = 4
Double once so x = 8
Increment once so x = 9
Double again so x = 18
Increment once so x = 19
```

**Example 3:**

```
Input: target = 10, maxDoubles = 4
Output: 4
Explanation: Initially, x = 1
Increment once so x = 2
Double once so x = 4
Increment once so x = 5
Double again so x = 10
```

**Constraints:**

- `1 <= target <= 109`
- `0 <= maxDoubles <= 100`

## Hints

- Solve the opposite problem: start at the given score and move to 1.
- It is better to use the move of the second type once we can to lose more scores fast.

## Similar Questions

- [将数字变成 0 的操作次数](https://leetcode.cn/problems/number-of-steps-to-reduce-a-number-to-zero/) (Easy)
- [将二进制表示减到 1 的步骤数](https://leetcode.cn/problems/number-of-steps-to-reduce-a-number-in-binary-representation-to-one/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minMoves(self, target: int, maxDoubles: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minMoves(int target, int maxDoubles) {
        
    }
};
```
