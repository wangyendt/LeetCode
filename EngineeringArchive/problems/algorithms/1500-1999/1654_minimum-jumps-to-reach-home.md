---
id: "1654"
slug: "minimum-jumps-to-reach-home"
difficulty: "Medium"
category: "Algorithms"
tags: ["breadth-first-search","array","hash-table"]
ac_rate: 37.186693632749844
likes: 241
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-jumps-to-reach-home/"
leetcode_com_url: "https://leetcode.com/problems/minimum-jumps-to-reach-home/"
---

# 1654. 到家的最少跳跃次数 / Minimum Jumps to Reach Home

## 中文题目

有一只跳蚤的家在数轴上的位置 `x` 处。请你帮助它从位置 `0` 出发，到达它的家。

跳蚤跳跃的规则如下：

- 它可以 **往前** 跳恰好 `a` 个位置（即往右跳）。
- 它可以 **往后** 跳恰好 `b` 个位置（即往左跳）。
- 它不能 **连续** 往后跳 `2` 次。
- 它不能跳到任何 `forbidden` 数组中的位置。

跳蚤可以往前跳 **超过** 它的家的位置，但是它 **不能跳到负整数** 的位置。

给你一个整数数组 `forbidden` ，其中 `forbidden[i]` 是跳蚤不能跳到的位置，同时给你整数 `a`， `b` 和 `x` ，请你返回跳蚤到家的最少跳跃次数。如果没有恰好到达 `x` 的可行方案，请你返回 `-1` 。

**示例 1：**

```
输入：forbidden = [14,4,18,1,15], a = 3, b = 15, x = 9
输出：3
解释：往前跳 3 次（0 -> 3 -> 6 -> 9），跳蚤就到家了。
```

**示例 2：**

```
输入：forbidden = [8,3,16,6,12,20], a = 15, b = 13, x = 11
输出：-1
```

**示例 3：**

```
输入：forbidden = [1,6,2,14,5,17,4], a = 16, b = 9, x = 7
输出：2
解释：往前跳一次（0 -> 16），然后往回跳一次（16 -> 7），跳蚤就到家了。
```

**提示：**

- `1 <= forbidden.length <= 1000`
- `1 <= a, b, forbidden[i] <= 2000`
- `0 <= x <= 2000`
- `forbidden` 中所有位置互不相同。
- 位置 `x` 不在 `forbidden` 中。

## English Statement

A certain bug's home is on the x-axis at position `x`. Help them get there from position `0`.

The bug jumps according to the following rules:

- It can jump exactly `a` positions **forward** (to the right).
- It can jump exactly `b` positions **backward** (to the left).
- It cannot jump backward twice in a row.
- It cannot jump to any `forbidden` positions.

The bug may jump forward **beyond** its home, but it **cannot jump** to positions numbered with **negative** integers.

Given an array of integers `forbidden`, where `forbidden[i]` means that the bug cannot jump to the position `forbidden[i]`, and integers `a`, `b`, and `x`, return *the minimum number of jumps needed for the bug to reach its home*. If there is no possible sequence of jumps that lands the bug on position `x`, return `-1.`

**Example 1:**

```
Input: forbidden = [14,4,18,1,15], a = 3, b = 15, x = 9
Output: 3
Explanation: 3 jumps forward (0 -> 3 -> 6 -> 9) will get the bug home.
```

**Example 2:**

```
Input: forbidden = [8,3,16,6,12,20], a = 15, b = 13, x = 11
Output: -1
```

**Example 3:**

```
Input: forbidden = [1,6,2,14,5,17,4], a = 16, b = 9, x = 7
Output: 2
Explanation: One jump forward (0 -> 16) then one jump backward (16 -> 7) will get the bug home.
```

**Constraints:**

- `1 <= forbidden.length <= 1000`
- `1 <= a, b, forbidden[i] <= 2000`
- `0 <= x <= 2000`
- All the elements in `forbidden` are distinct.
- Position `x` is not forbidden.

## Hints

- Think of the line as a graph
- to handle the no double back jumps condition you can handle it by holding the state of your previous jump

## Similar Questions

- [受限条件下可到达节点的数目](https://leetcode.cn/problems/reachable-nodes-with-restrictions/) (Medium)
- [达到末尾下标所需的最大跳跃次数](https://leetcode.cn/problems/maximum-number-of-jumps-to-reach-the-last-index/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumJumps(self, forbidden: List[int], a: int, b: int, x: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumJumps(vector<int>& forbidden, int a, int b, int x) {
        
    }
};
```
