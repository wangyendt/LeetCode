---
id: "1732"
slug: "find-the-highest-altitude"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","prefix-sum"]
ac_rate: 82.6899849018621
likes: 132
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-the-highest-altitude/"
leetcode_com_url: "https://leetcode.com/problems/find-the-highest-altitude/"
---

# 1732. 找到最高海拔 / Find the Highest Altitude

## 中文题目

有一个自行车手打算进行一场公路骑行，这条路线总共由 `n + 1` 个不同海拔的点组成。自行车手从海拔为 `0` 的点 `0` 开始骑行。

给你一个长度为 `n` 的整数数组 `gain` ，其中 `gain[i]` 是点 `i` 和点 `i + 1` 的 **净海拔高度差**（`0 <= i < n`）。请你返回 **最高点的海拔** 。

**示例 1：**

```
输入：gain = [-5,1,5,0,-7]
输出：1
解释：海拔高度依次为 [0,-5,-4,1,1,-6] 。最高海拔为 1 。
```

**示例 2：**

```
输入：gain = [-4,-3,-2,-1,4,3,2]
输出：0
解释：海拔高度依次为 [0,-4,-7,-9,-10,-6,-3,-1] 。最高海拔为 0 。
```

**提示：**

- `n == gain.length`
- `1 <= n <= 100`
- `-100 <= gain[i] <= 100`

## English Statement

There is a biker going on a road trip. The road trip consists of `n + 1` points at various altitudes. The biker starts his trip on point `0` with altitude equal `0`.

You are given an integer array `gain` of length `n` where `gain[i]` is the **net gain in altitude** between points `i`​​​​​​ and `i + 1` for all (`0 <= i < n)`. Return *the **highest altitude** of a point.*

**Example 1:**

```
Input: gain = [-5,1,5,0,-7]
Output: 1
Explanation: The altitudes are [0,-5,-4,1,1,-6]. The highest is 1.
```

**Example 2:**

```
Input: gain = [-4,-3,-2,-1,4,3,2]
Output: 0
Explanation: The altitudes are [0,-4,-7,-9,-10,-6,-3,-1]. The highest is 0.
```

**Constraints:**

- `n == gain.length`
- `1 <= n <= 100`
- `-100 <= gain[i] <= 100`

## Hints

- Let's note that the altitude of an element is the sum of gains of all the elements behind it
- Getting the altitudes can be done by getting the prefix sum array of the given array

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int largestAltitude(vector<int>& gain) {
        
    }
};
```
