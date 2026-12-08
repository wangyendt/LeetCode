---
id: "765"
slug: "couples-holding-hands"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","depth-first-search","breadth-first-search","union-find","graph"]
ac_rate: 66.94914354285471
likes: 603
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/couples-holding-hands/"
leetcode_com_url: "https://leetcode.com/problems/couples-holding-hands/"
---

# 765. 情侣牵手 / Couples Holding Hands

## 中文题目

`n` 对情侣坐在连续排列的 `2n` 个座位上，想要牵到对方的手。

人和座位由一个整数数组 `row` 表示，其中 `row[i]` 是坐在第 ` i  `个座位上的人的 **ID**。情侣们按顺序编号，第一对是 `(0, 1)`，第二对是 `(2, 3)`，以此类推，最后一对是 `(2n - 2, 2n - 1)`。

返回 *最少交换座位的次数，以便每对情侣可以并肩坐在一起*。 *每次*交换可选择任意两人，让他们站起来交换座位。

**示例 1:**

```
输入: row = [0,2,1,3]
输出: 1
解释: 只需要交换第二个人（row[1]）和第三个人（row[2]）的位置即可。
```

**示例 2:**

```
输入: row = [3,2,0,1]
输出: 0
解释: 无需交换座位，所有的情侣都已经可以手牵手了。
```

**提示:**

- `2n == row.length`
- `2 <= n <= 30`
- `n` 是偶数
- `0 <= row[i] < 2n`
- `row` 中所有元素均 **无重复**

## English Statement

There are `n` couples sitting in `2n` seats arranged in a row and want to hold hands.

The people and seats are represented by an integer array `row` where `row[i]` is the ID of the person sitting in the `ith` seat. The couples are numbered in order, the first couple being `(0, 1)`, the second couple being `(2, 3)`, and so on with the last couple being `(2n - 2, 2n - 1)`.

Return *the minimum number of swaps so that every couple is sitting side by side*. A swap consists of choosing any two people, then they stand up and switch seats.

**Example 1:**

```
Input: row = [0,2,1,3]
Output: 1
Explanation: We only need to swap the second (row[1]) and third (row[2]) person.
```

**Example 2:**

```
Input: row = [3,2,0,1]
Output: 0
Explanation: All couples are already seated side by side.
```

**Constraints:**

- `2n == row.length`
- `2 <= n <= 30`​​​​​​​
- `0 <= row[i] < 2n`
- All the elements of `row` are **unique**.

## Hints

- Say there are N two-seat couches. For each couple, draw an edge from the couch of one partner to the couch of the other partner.

## Similar Questions

- [缺失的第一个正数](https://leetcode.cn/problems/first-missing-positive/) (Hard)
- [丢失的数字](https://leetcode.cn/problems/missing-number/) (Easy)
- [相似度为 K 的字符串](https://leetcode.cn/problems/k-similar-strings/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minSwapsCouples(self, row: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minSwapsCouples(vector<int>& row) {
        
    }
};
```
