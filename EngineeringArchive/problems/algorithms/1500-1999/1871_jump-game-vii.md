---
id: "1871"
slug: "jump-game-vii"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","dynamic-programming","prefix-sum","sliding-window"]
ac_rate: 34.96898889369681
likes: 144
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/jump-game-vii/"
leetcode_com_url: "https://leetcode.com/problems/jump-game-vii/"
---

# 1871. 跳跃游戏 VII / Jump Game VII

## 中文题目

给你一个下标从 **0** 开始的二进制字符串 `s` 和两个整数 `minJump` 和 `maxJump` 。一开始，你在下标 `0` 处，且该位置的值一定为 `'0'` 。当同时满足如下条件时，你可以从下标 `i` 移动到下标 `j` 处：

- `i + minJump <= j <= min(i + maxJump, s.length - 1)` 且
- `s[j] == '0'`.

如果你可以到达 `s` 的下标 `s.length - 1` 处，请你返回 `true` ，否则返回 `false` 。

**示例 1：**

```
输入：s = "011010", minJump = 2, maxJump = 3
输出：true
解释：
第一步，从下标 0 移动到下标 3 。
第二步，从下标 3 移动到下标 5 。
```

**示例 2：**

```
输入：s = "01101110", minJump = 2, maxJump = 3
输出：false
```

**提示：**

- `2 <= s.length <= 105`
- `s[i]` 要么是 `'0'` ，要么是 `'1'`
- `s[0] == '0'`
- `1 <= minJump <= maxJump < s.length`

## English Statement

You are given a **0-indexed** binary string `s` and two integers `minJump` and `maxJump`. In the beginning, you are standing at index `0`, which is equal to `'0'`. You can move from index `i` to index `j` if the following conditions are fulfilled:

- `i + minJump <= j <= min(i + maxJump, s.length - 1)`, and
- `s[j] == '0'`.

Return `true` *if you can reach index* `s.length - 1` *in* `s`*, or* `false` *otherwise.*

**Example 1:**

```
Input: s = "011010", minJump = 2, maxJump = 3
Output: true
Explanation:
In the first step, move from index 0 to index 3. 
In the second step, move from index 3 to index 5.
```

**Example 2:**

```
Input: s = "01101110", minJump = 2, maxJump = 3
Output: false
```

**Constraints:**

- `2 <= s.length <= 105`
- `s[i]` is either `'0'` or `'1'`.
- `s[0] == '0'`
- `1 <= minJump <= maxJump < s.length`

## Hints

- Consider for each reachable index i the interval \[i + a, i + b\].
- Use partial sums to mark the intervals as reachable.

## Similar Questions

- [跳跃游戏 II](https://leetcode.cn/problems/jump-game-ii/) (Medium)
- [跳跃游戏](https://leetcode.cn/problems/jump-game/) (Medium)
- [跳跃游戏 III](https://leetcode.cn/problems/jump-game-iii/) (Medium)
- [跳跃游戏 IV](https://leetcode.cn/problems/jump-game-iv/) (Hard)
- [跳跃游戏 V](https://leetcode.cn/problems/jump-game-v/) (Hard)
- [跳跃游戏 VI](https://leetcode.cn/problems/jump-game-vi/) (Medium)
- [跳跃游戏 VII](https://leetcode.cn/problems/jump-game-vii/) (Medium)
- [跳跃游戏 VIII](https://leetcode.cn/problems/jump-game-viii/) (Medium)
- [统计范围内的元音字符串数](https://leetcode.cn/problems/count-vowel-strings-in-ranges/) (Medium)
- [达到末尾下标所需的最大跳跃次数](https://leetcode.cn/problems/maximum-number-of-jumps-to-reach-the-last-index/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canReach(string s, int minJump, int maxJump) {
        
    }
};
```
