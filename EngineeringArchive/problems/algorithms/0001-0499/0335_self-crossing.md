---
id: "335"
slug: "self-crossing"
difficulty: "Hard"
category: "Algorithms"
tags: ["geometry","array","math"]
ac_rate: 42.7212441777848
likes: 187
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/self-crossing/"
leetcode_com_url: "https://leetcode.com/problems/self-crossing/"
---

# 335. 路径交叉 / Self Crossing

## 中文题目

给你一个整数数组 `distance` 。

从 **X-Y** 平面上的点 `(0,0)` 开始，先向北移动 `distance[0]` 米，然后向西移动 `distance[1]` 米，向南移动 `distance[2]` 米，向东移动 `distance[3]` 米，持续移动。也就是说，每次移动后你的方位会发生逆时针变化。

判断你所经过的路径是否相交。如果相交，返回 `true` ；否则，返回 `false` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/03/14/selfcross1-plane.jpg)

```
输入：distance = [2,1,1,2]
输出：true
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/03/14/selfcross2-plane.jpg)

```
输入：distance = [1,2,3,4]
输出：false
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2021/03/14/selfcross3-plane.jpg)

```
输入：distance = [1,1,1,1]
输出：true
```

**提示：**

- `1 <= distance.length <= 105`
- `1 <= distance[i] <= 105`

## English Statement

You are given an array of integers `distance`.

You start at the point `(0, 0)` on an **X-Y plane,** and you move `distance[0]` meters to the north, then `distance[1]` meters to the west, `distance[2]` meters to the south, `distance[3]` meters to the east, and so on. In other words, after each move, your direction changes counter-clockwise.

Return `true` *if your path crosses itself or* `false` *if it does not*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/12/21/11.jpg)

```
Input: distance = [2,1,1,2]
Output: true
Explanation: The path crosses itself at the point (0, 1).
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/12/21/22.jpg)

```
Input: distance = [1,2,3,4]
Output: false
Explanation: The path does not cross itself at any point.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2022/12/21/33.jpg)

```
Input: distance = [1,1,1,2,1]
Output: true
Explanation: The path crosses itself at the point (0, 0).
```

**Constraints:**

- `1 <= distance.length <= 105`
- `1 <= distance[i] <= 105`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isSelfCrossing(self, distance: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isSelfCrossing(vector<int>& distance) {
        
    }
};
```
