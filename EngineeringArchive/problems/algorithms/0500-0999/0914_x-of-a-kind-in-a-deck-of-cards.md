---
id: "914"
slug: "x-of-a-kind-in-a-deck-of-cards"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","math","counting","greatest-common-divisor","number-theory","euclidean-algorithm"]
ac_rate: 37.29087797541876
likes: 324
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/x-of-a-kind-in-a-deck-of-cards/"
leetcode_com_url: "https://leetcode.com/problems/x-of-a-kind-in-a-deck-of-cards/"
---

# 914. 卡牌分组 / X of a Kind in a Deck of Cards

## 中文题目

给定一副牌，每张牌上都写着一个整数。

此时，你需要选定一个数字 `X`，使我们可以将整副牌按下述规则分成 1 组或更多组：

- 每组都有 `X` 张牌。
- 组内所有的牌上都写着相同的整数。

仅当你可选的 `X >= 2` 时返回 `true`。

**示例 1：**

```
输入：deck = [1,2,3,4,4,3,2,1]
输出：true
解释：可行的分组是 [1,1]，[2,2]，[3,3]，[4,4]
```

**示例 2：**

```
输入：deck = [1,1,1,2,2,2,3,3]
输出：false
解释：没有满足要求的分组。
```

**提示：**

- `1 <= deck.length <= 104`
- `0 <= deck[i] < 104`

## English Statement

You are given an integer array `deck` where `deck[i]` represents the number written on the `ith` card.

Partition the cards into **one or more groups** such that:

- Each group has **exactly** `x` cards where `x > 1`, and
- All the cards in one group have the same integer written on them.

Return `true` *if such partition is possible, or* `false` *otherwise*.

**Example 1:**

```
Input: deck = [1,2,3,4,4,3,2,1]
Output: true
Explanation: Possible partition [1,1],[2,2],[3,3],[4,4].
```

**Example 2:**

```
Input: deck = [1,1,1,2,2,2,3,3]
Output: false
Explanation: No possible partition.
```

**Constraints:**

- `1 <= deck.length <= 104`
- `0 <= deck[i] < 104`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def hasGroupsSizeX(self, deck: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool hasGroupsSizeX(vector<int>& deck) {
        
    }
};
```
