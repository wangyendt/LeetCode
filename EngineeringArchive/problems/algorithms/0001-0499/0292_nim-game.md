---
id: "292"
slug: "nim-game"
difficulty: "Easy"
category: "Algorithms"
tags: ["brainteaser","minimax-algorithm","math","game-theory","nim-game","impartial-game"]
ac_rate: 70.70193118888098
likes: 813
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/nim-game/"
leetcode_com_url: "https://leetcode.com/problems/nim-game/"
---

# 292. Nim 游戏 / Nim Game

## 中文题目

你和你的朋友，两个人一起玩 [Nim 游戏](https://baike.baidu.com/item/Nim%E6%B8%B8%E6%88%8F/6737105)：

- 桌子上有一堆石头。
- 你们轮流进行自己的回合， **你作为先手** 。
- 每一回合，轮到的人拿掉 1 - 3 块石头。
- 拿掉最后一块石头的人就是获胜者。

假设你们每一步都是最优解。请编写一个函数，来判断你是否可以在给定石头数量为 `n` 的情况下赢得游戏。如果可以赢，返回 `true`；否则，返回 `false` 。

**示例 1：**

```
输入：n = 4
输出：false 
解释：以下是可能的结果:
1. 移除1颗石头。你的朋友移走了3块石头，包括最后一块。你的朋友赢了。
2. 移除2个石子。你的朋友移走2块石头，包括最后一块。你的朋友赢了。
3.你移走3颗石子。你的朋友移走了最后一块石头。你的朋友赢了。
在所有结果中，你的朋友是赢家。
```

**示例 2：**

```
输入：n = 1
输出：true
```

**示例 3：**

```
输入：n = 2
输出：true
```

**提示：**

- `1 <= n <= 231 - 1`

## English Statement

You are playing the following Nim Game with your friend:

- Initially, there is a heap of stones on the table.
- You and your friend will alternate taking turns, and **you go first**.
- On each turn, the person whose turn it is will remove 1 to 3 stones from the heap.
- The one who removes the last stone is the winner.

Given `n`, the number of stones in the heap, return `true` *if you can win the game assuming both you and your friend play optimally, otherwise return* `false`.

**Example 1:**

```
Input: n = 4
Output: false
Explanation: These are the possible outcomes:
1. You remove 1 stone. Your friend removes 3 stones, including the last stone. Your friend wins.
2. You remove 2 stones. Your friend removes 2 stones, including the last stone. Your friend wins.
3. You remove 3 stones. Your friend removes the last stone. Your friend wins.
In all outcomes, your friend wins.
```

**Example 2:**

```
Input: n = 1
Output: true
```

**Example 3:**

```
Input: n = 2
Output: true
```

**Constraints:**

- `1 <= n <= 231 - 1`

## Hints

- If there are 5 stones in the heap, could you figure out a way to remove the stones such that you will always be the winner?

## Similar Questions

- [翻转游戏 II](https://leetcode.cn/problems/flip-game-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def canWinNim(self, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canWinNim(int n) {
        
    }
};
```
