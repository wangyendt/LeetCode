---
id: "2549"
slug: "count-distinct-numbers-on-board"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","math","simulation"]
ac_rate: 68.22397722576794
likes: 63
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-distinct-numbers-on-board/"
leetcode_com_url: "https://leetcode.com/problems/count-distinct-numbers-on-board/"
---

# 2549. 统计桌面上的不同数字 / Count Distinct Numbers on Board

## 中文题目

给你一个正整数 `n` ，开始时，它放在桌面上。在 `109` 天内，每天都要执行下述步骤：

- 对于出现在桌面上的每个数字 `x` ，找出符合 `1 <= i <= n` 且满足 `x % i == 1` 的所有数字 `i` 。
- 然后，将这些数字放在桌面上。

返回在 `109` 天之后，出现在桌面上的 **不同** 整数的数目。

**注意：**

- 一旦数字放在桌面上，则会一直保留直到结束。
- `%` 表示取余运算。例如，`14 % 3` 等于 `2` 。

**示例 1：**

```
输入：n = 5
输出：4
解释：最开始，5 在桌面上。 
第二天，2 和 4 也出现在桌面上，因为 5 % 2 == 1 且 5 % 4 == 1 。 
再过一天 3 也出现在桌面上，因为 4 % 3 == 1 。 
在十亿天结束时，桌面上的不同数字有 2 、3 、4 、5 。
```

**示例 2：**

```
输入：n = 3 
输出：2
解释： 
因为 3 % 2 == 1 ，2 也出现在桌面上。 
在十亿天结束时，桌面上的不同数字只有两个：2 和 3 。 
```

**提示：**

- `1 <= n <= 100`

## English Statement

You are given a positive integer `n`, that is initially placed on a board. Every day, for `109` days, you perform the following procedure:

- For each number `x` present on the board, find all numbers `1 <= i <= n` such that `x % i == 1`.
- Then, place those numbers on the board.

Return *the number of **distinct** integers present on the board after* `109` *days have elapsed*.

**Note:**

- Once a number is placed on the board, it will remain on it until the end.
- `%` stands for the modulo operation. For example, `14 % 3` is `2`.

**Example 1:**

```
Input: n = 5
Output: 4
Explanation: Initially, 5 is present on the board. 
The next day, 2 and 4 will be added since 5 % 2 == 1 and 5 % 4 == 1. 
After that day, 3 will be added to the board because 4 % 3 == 1. 
At the end of a billion days, the distinct numbers on the board will be 2, 3, 4, and 5. 
```

**Example 2:**

```
Input: n = 3
Output: 2
Explanation: 
Since 3 % 2 == 1, 2 will be added to the board. 
After a billion days, the only two distinct numbers on the board are 2 and 3. 
```

**Constraints:**

- `1 <= n <= 100`

## Hints

- For n > 2, n % (n - 1) == 1 thus n - 1 will be added on the board the next day.
- As the operations are performed for so long time, all the numbers lesser than n except 1 will be added to the board.
- What will happen if n == 1?

## Similar Questions

- [比赛中的配对次数](https://leetcode.cn/problems/count-of-matches-in-tournament/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def distinctIntegers(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int distinctIntegers(int n) {
        
    }
};
```
