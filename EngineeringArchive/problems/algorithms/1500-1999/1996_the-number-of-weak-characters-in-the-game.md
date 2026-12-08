---
id: "1996"
slug: "the-number-of-weak-characters-in-the-game"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","array","sorting","monotonic-stack"]
ac_rate: 42.28692510945737
likes: 213
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/the-number-of-weak-characters-in-the-game/"
leetcode_com_url: "https://leetcode.com/problems/the-number-of-weak-characters-in-the-game/"
---

# 1996. 游戏中弱角色的数量 / The Number of Weak Characters in the Game

## 中文题目

你正在参加一个多角色游戏，每个角色都有两个主要属性：**攻击** 和 **防御** 。给你一个二维整数数组 `properties` ，其中 `properties[i] = [attacki, defensei]` 表示游戏中第 `i` 个角色的属性。

如果存在一个其他角色的攻击和防御等级 **都严格高于** 该角色的攻击和防御等级，则认为该角色为 **弱角色** 。更正式地，如果认为角色 `i` **弱于** 存在的另一个角色 `j` ，那么 `attackj > attacki` 且 `defensej > defensei` 。

返回 **弱角色** 的数量。

**示例 1：**

```
输入：properties = [[5,5],[6,3],[3,6]]
输出：0
解释：不存在攻击和防御都严格高于其他角色的角色。
```

**示例 2：**

```
输入：properties = [[2,2],[3,3]]
输出：1
解释：第一个角色是弱角色，因为第二个角色的攻击和防御严格大于该角色。
```

**示例 3：**

```
输入：properties = [[1,5],[10,4],[4,3]]
输出：1
解释：第三个角色是弱角色，因为第二个角色的攻击和防御严格大于该角色。
```

**提示：**

- `2 <= properties.length <= 105`
- `properties[i].length == 2`
- `1 <= attacki, defensei <= 105`

## English Statement

You are playing a game that contains multiple characters, and each of the characters has **two** main properties: **attack** and **defense**. You are given a 2D integer array `properties` where `properties[i] = [attacki, defensei]` represents the properties of the `ith` character in the game.

A character is said to be **weak** if any other character has **both** attack and defense levels **strictly greater** than this character's attack and defense levels. More formally, a character `i` is said to be **weak** if there exists another character `j` where `attackj > attacki` and `defensej > defensei`.

Return *the number of **weak** characters*.

**Example 1:**

```
Input: properties = [[5,5],[6,3],[3,6]]
Output: 0
Explanation: No character has strictly greater attack and defense than the other.
```

**Example 2:**

```
Input: properties = [[2,2],[3,3]]
Output: 1
Explanation: The first character is weak because the second character has a strictly greater attack and defense.
```

**Example 3:**

```
Input: properties = [[1,5],[10,4],[4,3]]
Output: 1
Explanation: The third character is weak because the second character has a strictly greater attack and defense.
```

**Constraints:**

- `2 <= properties.length <= 105`
- `properties[i].length == 2`
- `1 <= attacki, defensei <= 105`

## Hints

- Sort the array on the basis of the attack values and group characters with the same attack together. How can you use these groups?
- Characters in one group will always have a lesser attack value than the characters of the next group. Hence, we will only need to check if there is a higher defense value present in the next groups.

## Similar Questions

- [俄罗斯套娃信封问题](https://leetcode.cn/problems/russian-doll-envelopes/) (Hard)
- [堆叠长方体的最大高度](https://leetcode.cn/problems/maximum-height-by-stacking-cuboids/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numberOfWeakCharacters(self, properties: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfWeakCharacters(vector<vector<int>>& properties) {
        
    }
};
```
