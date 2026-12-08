---
id: "3232"
slug: "find-if-digit-game-can-be-won"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 86.40086726090098
likes: 28
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-if-digit-game-can-be-won/"
leetcode_com_url: "https://leetcode.com/problems/find-if-digit-game-can-be-won/"
---

# 3232. 判断是否可以赢得数字游戏 / Find if Digit Game Can Be Won

## 中文题目

给你一个 **正整数** 数组 `nums`。

Alice 和 Bob 正在玩游戏。在游戏中，Alice 可以从 `nums` 中选择所有个位数 **或** 所有两位数，剩余的数字归 Bob 所有。如果 Alice 所选数字之和 **严格大于** Bob 的数字之和，则 Alice 获胜。

如果 Alice 能赢得这场游戏，返回 `true`；否则，返回 `false`。

**示例 1：**

**输入：**nums = \[1,2,3,4,10\]

**输出：**false

**解释：**

Alice 不管选个位数还是两位数都无法赢得比赛。

**示例 2：**

**输入：**nums = \[1,2,3,4,5,14\]

**输出：**true

**解释：**

Alice 选择个位数可以赢得比赛，所选数字之和为 15。

**示例 3：**

**输入：**nums = \[5,5,5,25\]

**输出：**true

**解释：**

Alice 选择两位数可以赢得比赛，所选数字之和为 25。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 99`

## English Statement

You are given an array of **positive** integers `nums`.

Alice and Bob are playing a game. In the game, Alice can choose **either** all single-digit numbers or all double-digit numbers from `nums`, and the rest of the numbers are given to Bob. Alice wins if the sum of her numbers is **strictly greater** than the sum of Bob's numbers.

Return `true` if Alice can win this game, otherwise, return `false`.

**Example 1:**

**Input:** nums = \[1,2,3,4,10\]

**Output:** false

**Explanation:**

Alice cannot win by choosing either single-digit or double-digit numbers.

**Example 2:**

**Input:** nums = \[1,2,3,4,5,14\]

**Output:** true

**Explanation:**

Alice can win by choosing single-digit numbers which have a sum equal to 15.

**Example 3:**

**Input:** nums = \[5,5,5,25\]

**Output:** true

**Explanation:**

Alice can win by choosing double-digit numbers which have a sum equal to 25.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 99`

## Hints

- Alice wins if the sum of all single-digit numbers and the sum of all double-digit numbers are different.

## Similar Questions

- [统计位数为偶数的数字](https://leetcode.cn/problems/find-numbers-with-even-number-of-digits/) (Easy)
- [统计各位数字之和为偶数的整数个数](https://leetcode.cn/problems/count-integers-with-even-digit-sum/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canAliceWin(vector<int>& nums) {
        
    }
};
```
