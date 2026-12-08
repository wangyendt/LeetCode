---
id: "2938"
slug: "separate-black-and-white-balls"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","two-pointers","string"]
ac_rate: 65.2337772092917
likes: 56
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/separate-black-and-white-balls/"
leetcode_com_url: "https://leetcode.com/problems/separate-black-and-white-balls/"
---

# 2938. 区分黑球与白球 / Separate Black and White Balls

## 中文题目

桌子上有 `n` 个球，每个球的颜色不是黑色，就是白色。

给你一个长度为 `n` 、下标从 **0** 开始的二进制字符串 `s`，其中 `1` 和 `0` 分别代表黑色和白色的球。

在每一步中，你可以选择两个相邻的球并交换它们。

返回「将所有黑色球都移到右侧，所有白色球都移到左侧所需的 **最小步数**」。

**示例 1：**

```
输入：s = "101"
输出：1
解释：我们可以按以下方式将所有黑色球移到右侧：
- 交换 s[0] 和 s[1]，s = "011"。
最开始，1 没有都在右侧，需要至少 1 步将其移到右侧。
```

**示例 2：**

```
输入：s = "100"
输出：2
解释：我们可以按以下方式将所有黑色球移到右侧：
- 交换 s[0] 和 s[1]，s = "010"。
- 交换 s[1] 和 s[2]，s = "001"。
可以证明所需的最小步数为 2 。
```

**示例 3：**

```
输入：s = "0111"
输出：0
解释：所有黑色球都已经在右侧。
```

**提示：**

- `1 <= n == s.length <= 105`
- `s[i]` 不是 `'0'`，就是 `'1'`。

## English Statement

There are `n` balls on a table, each ball has a color black or white.

You are given a **0-indexed** binary string `s` of length `n`, where `1` and `0` represent black and white balls, respectively.

In each step, you can choose two adjacent balls and swap them.

Return *the **minimum** number of steps to group all the black balls to the right and all the white balls to the left*.

**Example 1:**

```
Input: s = "101"
Output: 1
Explanation: We can group all the black balls to the right in the following way:
- Swap s[0] and s[1], s = "011".
Initially, 1s are not grouped together, requiring at least 1 step to group them to the right.
```

**Example 2:**

```
Input: s = "100"
Output: 2
Explanation: We can group all the black balls to the right in the following way:
- Swap s[0] and s[1], s = "010".
- Swap s[1] and s[2], s = "001".
It can be proven that the minimum number of steps needed is 2.
```

**Example 3:**

```
Input: s = "0111"
Output: 0
Explanation: All the black balls are already grouped to the right.
```

**Constraints:**

- `1 <= n == s.length <= 105`
- `s[i]` is either `'0'` or `'1'`.

## Hints

- Every `1` in the string `s` should be swapped with every `0` on its right side.
- Iterate right to left and count the number of `0` that have already occurred, whenever you iterate on `1` add that counter to the answer.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumSteps(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minimumSteps(string s) {
        
    }
};
```
