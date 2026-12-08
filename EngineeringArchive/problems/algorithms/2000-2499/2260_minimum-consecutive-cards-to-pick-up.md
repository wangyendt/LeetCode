---
id: "2260"
slug: "minimum-consecutive-cards-to-pick-up"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","sliding-window"]
ac_rate: 56.680742896970195
likes: 48
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-consecutive-cards-to-pick-up/"
leetcode_com_url: "https://leetcode.com/problems/minimum-consecutive-cards-to-pick-up/"
---

# 2260. 必须拿起的最小连续卡牌数 / Minimum Consecutive Cards to Pick Up

## 中文题目

给你一个整数数组 `cards` ，其中 `cards[i]` 表示第 `i` 张卡牌的 **值** 。如果两张卡牌的值相同，则认为这一对卡牌 **匹配** 。

返回你必须拿起的最小连续卡牌数，以使在拿起的卡牌中有一对匹配的卡牌。如果无法得到一对匹配的卡牌，返回 `-1` 。

**示例 1：**

```
输入：cards = [3,4,2,3,4,7]
输出：4
解释：拿起卡牌 [3,4,2,3] 将会包含一对值为 3 的匹配卡牌。注意，拿起 [4,2,3,4] 也是最优方案。
```

**示例 2：**

```
输入：cards = [1,0,5,3]
输出：-1
解释：无法找出含一对匹配卡牌的一组连续卡牌。
```

**提示：**

- `1 <= cards.length <= 105`
- `0 <= cards[i] <= 106`

## English Statement

You are given an integer array `cards` where `cards[i]` represents the **value** of the `ith` card. A pair of cards are **matching** if the cards have the **same** value.

Return *the **minimum** number of **consecutive** cards you have to pick up to have a pair of **matching** cards among the picked cards.* If it is impossible to have matching cards, return `-1`.

**Example 1:**

```
Input: cards = [3,4,2,3,4,7]
Output: 4
Explanation: We can pick up the cards [3,4,2,3] which contain a matching pair of cards with value 3. Note that picking up the cards [4,2,3,4] is also optimal.
```

**Example 2:**

```
Input: cards = [1,0,5,3]
Output: -1
Explanation: There is no way to pick up a set of consecutive cards that contain a pair of matching cards.
```

**Constraints:**

- `1 <= cards.length <= 105`
- `0 <= cards[i] <= 106`

## Hints

- Iterate through the cards and store the location of the last occurrence of each number.
- What data structure could you use to get the last occurrence of a number in O(1) or O(log n)?

## Similar Questions

- [无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumCardPickup(self, cards: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumCardPickup(vector<int>& cards) {
        
    }
};
```
