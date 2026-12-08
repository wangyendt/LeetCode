---
id: "2274"
slug: "maximum-consecutive-floors-without-special-floors"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sorting"]
ac_rate: 60.24259040023262
likes: 41
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-consecutive-floors-without-special-floors/"
leetcode_com_url: "https://leetcode.com/problems/maximum-consecutive-floors-without-special-floors/"
---

# 2274. 不含特殊楼层的最大连续楼层数 / Maximum Consecutive Floors Without Special Floors

## 中文题目

Alice 管理着一家公司，并租用大楼的部分楼层作为办公空间。Alice 决定将一些楼层作为 **特殊楼层** ，仅用于放松。

给你两个整数 `bottom` 和 `top` ，表示 Alice 租用了从 `bottom` 到 `top`（含 `bottom` 和 `top` 在内）的所有楼层。另给你一个整数数组 `special` ，其中 `special[i]` 表示 Alice 指定用于放松的特殊楼层。

返回不含特殊楼层的 **最大** 连续楼层数。

**示例 1：**

```
输入：bottom = 2, top = 9, special = [4,6]
输出：3
解释：下面列出的是不含特殊楼层的连续楼层范围：
- (2, 3) ，楼层数为 2 。
- (5, 5) ，楼层数为 1 。
- (7, 9) ，楼层数为 3 。
因此，返回最大连续楼层数 3 。
```

**示例 2：**

```
输入：bottom = 6, top = 8, special = [7,6,8]
输出：0
解释：每层楼都被规划为特殊楼层，所以返回 0 。
```

**提示**

- `1 <= special.length <= 105`
- `1 <= bottom <= special[i] <= top <= 109`
- `special` 中的所有值 **互不相同**

## English Statement

Alice manages a company and has rented some floors of a building as office space. Alice has decided some of these floors should be **special floors**, used for relaxation only.

You are given two integers `bottom` and `top`, which denote that Alice has rented all the floors from `bottom` to `top` (**inclusive**). You are also given the integer array `special`, where `special[i]` denotes a special floor that Alice has designated for relaxation.

Return *the **maximum** number of consecutive floors without a special floor*.

**Example 1:**

```
Input: bottom = 2, top = 9, special = [4,6]
Output: 3
Explanation: The following are the ranges (inclusive) of consecutive floors without a special floor:
- (2, 3) with a total amount of 2 floors.
- (5, 5) with a total amount of 1 floor.
- (7, 9) with a total amount of 3 floors.
Therefore, we return the maximum number which is 3 floors.
```

**Example 2:**

```
Input: bottom = 6, top = 8, special = [7,6,8]
Output: 0
Explanation: Every floor rented is a special floor, so we return 0.
```

**Constraints:**

- `1 <= special.length <= 105`
- `1 <= bottom <= special[i] <= top <= 109`
- All the values of `special` are **unique**.

## Hints

- Say we have a pair of special floors (x, y) with no other special floors in between. There are x - y - 1 consecutive floors in between them without a special floor.
- Say there are n special floors. After sorting special, we have answer = max(answer, special\[i\] – special\[i – 1\] – 1) for all 0 < i < n.
- However, there are two special cases left to consider: the floors before special\[0\] and after special\[n-1\].
- To consider these cases, we have answer = max(answer, special\[0\] – bottom, top – special\[n-1\]).

## Similar Questions

- [最长连续序列](https://leetcode.cn/problems/longest-consecutive-sequence/) (Medium)
- [最大间距](https://leetcode.cn/problems/maximum-gap/) (Medium)
- [两点之间不包含任何点的最宽垂直区域](https://leetcode.cn/problems/widest-vertical-area-between-two-points-containing-no-points/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maxConsecutive(self, bottom: int, top: int, special: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxConsecutive(int bottom, int top, vector<int>& special) {
        
    }
};
```
