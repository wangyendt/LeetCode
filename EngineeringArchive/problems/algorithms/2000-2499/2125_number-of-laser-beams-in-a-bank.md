---
id: "2125"
slug: "number-of-laser-beams-in-a-bank"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","string","matrix"]
ac_rate: 85.38096046156457
likes: 43
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-laser-beams-in-a-bank/"
leetcode_com_url: "https://leetcode.com/problems/number-of-laser-beams-in-a-bank/"
---

# 2125. 银行中的激光束数量 / Number of Laser Beams in a Bank

## 中文题目

银行内部的防盗安全装置已经激活。给你一个下标从 **0** 开始的二进制字符串数组 `bank` ，表示银行的平面图，这是一个大小为 `m x n` 的二维矩阵。 `bank[i]` 表示第 `i` 行的设备分布，由若干 `'0'` 和若干 `'1'` 组成。`'0'` 表示单元格是空的，而 `'1'` 表示单元格有一个安全设备。

对任意两个安全设备而言，**如果****同时** 满足下面两个条件，则二者之间存在 **一个** 激光束：

- 两个设备位于两个 **不同行** ：`r1` 和 `r2` ，其中 `r1 < r2` 。
- 满足 `r1 < i < r2` 的 **所有** 行 `i` ，都 **没有安全设备** 。

激光束是独立的，也就是说，一个激光束既不会干扰另一个激光束，也不会与另一个激光束合并成一束。

返回银行中激光束的总数量。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/12/24/laser1.jpg)

```
输入：bank = ["011001","000000","010100","001000"]
输出：8
解释：在下面每组设备对之间，存在一条激光束。总共是 8 条激光束：
 * bank[0][1] -- bank[2][1]
 * bank[0][1] -- bank[2][3]
 * bank[0][2] -- bank[2][1]
 * bank[0][2] -- bank[2][3]
 * bank[0][5] -- bank[2][1]
 * bank[0][5] -- bank[2][3]
 * bank[2][1] -- bank[3][2]
 * bank[2][3] -- bank[3][2]
注意，第 0 行和第 3 行上的设备之间不存在激光束。
这是因为第 2 行存在安全设备，这不满足第 2 个条件。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/12/24/laser2.jpg)

```
输入：bank = ["000","111","000"]
输出：0
解释：不存在两个位于不同行的设备
```

**提示：**

- `m == bank.length`
- `n == bank[i].length`
- `1 <= m, n <= 500`
- `bank[i][j]` 为 `'0'` 或 `'1'`

## English Statement

Anti-theft security devices are activated inside a bank. You are given a **0-indexed** binary string array `bank` representing the floor plan of the bank, which is an `m x n` 2D matrix. `bank[i]` represents the `ith` row, consisting of `'0'`s and `'1'`s. `'0'` means the cell is empty, while`'1'` means the cell has a security device.

There is **one** laser beam between any **two** security devices **if both** conditions are met:

- The two devices are located on two **different rows**: `r1` and `r2`, where `r1 < r2`.
- For **each** row `i` where `r1 < i < r2`, there are **no security devices** in the `ith` row.

Laser beams are independent, i.e., one beam does not interfere nor join with another.

Return *the total number of laser beams in the bank*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/12/24/laser1.jpg)

```
Input: bank = ["011001","000000","010100","001000"]
Output: 8
Explanation: Between each of the following device pairs, there is one beam. In total, there are 8 beams:
 * bank[0][1] -- bank[2][1]
 * bank[0][1] -- bank[2][3]
 * bank[0][2] -- bank[2][1]
 * bank[0][2] -- bank[2][3]
 * bank[0][5] -- bank[2][1]
 * bank[0][5] -- bank[2][3]
 * bank[2][1] -- bank[3][2]
 * bank[2][3] -- bank[3][2]
Note that there is no beam between any device on the 0th row with any on the 3rd row.
This is because the 2nd row contains security devices, which breaks the second condition.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/12/24/laser2.jpg)

```
Input: bank = ["000","111","000"]
Output: 0
Explanation: There does not exist two devices located on two different rows.
```

**Constraints:**

- `m == bank.length`
- `n == bank[i].length`
- `1 <= m, n <= 500`
- `bank[i][j]` is either `'0'` or `'1'`.

## Hints

- What is the commonality between security devices on the same row?
- Each device on the same row has the same number of beams pointing towards the devices on the next row with devices.
- If you were given an integer array where each element is the number of security devices on each row, can you solve it?
- Convert the input to such an array, skip any row with no security device, then find the sum of the product between adjacent elements.

## Similar Questions

- [矩阵置零](https://leetcode.cn/problems/set-matrix-zeroes/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numberOfBeams(self, bank: List[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfBeams(vector<string>& bank) {
        
    }
};
```
