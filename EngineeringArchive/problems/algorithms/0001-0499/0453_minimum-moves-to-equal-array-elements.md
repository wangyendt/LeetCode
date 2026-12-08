---
id: "453"
slug: "minimum-moves-to-equal-array-elements"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 62.401699134333164
likes: 635
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-moves-to-equal-array-elements/"
leetcode_com_url: "https://leetcode.com/problems/minimum-moves-to-equal-array-elements/"
---

# 453. 最小操作次数使数组元素相等 / Minimum Moves to Equal Array Elements

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

返回让数组所有元素相等的最小操作次数。

每次操作中，你必须将数组中的 `n - 1` 个元素增加 `1` 。

**示例 1：**

```
输入：nums = [1,2,3]
输出：3
解释：
只需要3次操作（注意每次操作会增加两个元素的值）：
[1,2,3]  =>  [2,3,3]  =>  [3,4,3]  =>  [4,4,4]
```

**示例 2：**

```
输入：nums = [1,1,1]
输出：0
```

**提示：**

- `n == nums.length`
- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`
- 答案保证符合 **32-bit** 整数

## English Statement

You are given an integer array `nums` of size `n`.

Return the **minimum** number of moves required to make all array elements **equal**.

In one move, you must increment `n - 1` elements of the array by 1.

**Example 1:**

```
Input: nums = [1,2,3]
Output: 3
Explanation: Only three moves are needed (remember each move increments two elements):
[1,2,3]  =>  [2,3,3]  =>  [3,4,3]  =>  [4,4,4]
```

**Example 2:**

```
Input: nums = [1,1,1]
Output: 0
```

**Constraints:**

- `n == nums.length`
- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`
- The answer is guaranteed to fit in a **32-bit** integer.

## Hints

_No hints available._

## Similar Questions

- [最小操作次数使数组元素相等 II](https://leetcode.cn/problems/minimum-moves-to-equal-array-elements-ii/) (Medium)
- [同时运行 N 台电脑的最长时间](https://leetcode.cn/problems/maximum-running-time-of-n-computers/) (Hard)
- [通过倒水操作让所有的水桶所含水量相等](https://leetcode.cn/problems/pour-water-between-buckets-to-make-water-levels-equal/) (Medium)
- [划分技能点相等的团队](https://leetcode.cn/problems/divide-players-into-teams-of-equal-skill/) (Medium)
- [使所有元素都可以被 3 整除的最少操作数](https://leetcode.cn/problems/find-minimum-operations-to-make-all-elements-divisible-by-three/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minMoves(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minMoves(vector<int>& nums) {
        
    }
};
```
