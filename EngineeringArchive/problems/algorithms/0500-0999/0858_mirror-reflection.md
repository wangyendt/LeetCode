---
id: "858"
slug: "mirror-reflection"
difficulty: "Medium"
category: "Algorithms"
tags: ["geometry","math","greatest-common-divisor","number-theory","least-common-multiple"]
ac_rate: 59.562109025915994
likes: 108
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/mirror-reflection/"
leetcode_com_url: "https://leetcode.com/problems/mirror-reflection/"
---

# 858. 镜面反射 / Mirror Reflection

## 中文题目

有一个特殊的正方形房间，每面墙上都有一面镜子。除西南角以外，每个角落都放有一个接受器，编号为 `0`， `1`，以及 `2`。

正方形房间的墙壁长度为 `p`，一束激光从西南角射出，首先会与东墙相遇，入射点到接收器 `0` 的距离为 `q` 。

返回光线最先遇到的接收器的编号（保证光线最终会遇到一个接收器）。

**示例 1：**

![](https://s3-lc-upload.s3.amazonaws.com/uploads/2018/06/18/reflection.png)

```
输入：p = 2, q = 1
输出：2
解释：这条光线在第一次被反射回左边的墙时就遇到了接收器 2 。
```

**示例 2：**

```
输入：p = 3, q = 1
输入：1
```

**提示：**

- `1 <= q <= p <= 1000`

## English Statement

There is a special square room with mirrors on each of the four walls. Except for the southwest corner, there are receptors on each of the remaining corners, numbered `0`, `1`, and `2`.

The square room has walls of length `p` and a laser ray from the southwest corner first meets the east wall at a distance `q` from the `0th` receptor.

Given the two integers `p` and `q`, return *the number of the receptor that the ray meets first*.

The test cases are guaranteed so that the ray will meet a receptor eventually.

**Example 1:**

![](https://s3-lc-upload.s3.amazonaws.com/uploads/2018/06/18/reflection.png)

```
Input: p = 2, q = 1
Output: 2
Explanation: The ray meets receptor 2 the first time it gets reflected back to the left wall.
```

**Example 2:**

```
Input: p = 3, q = 1
Output: 1
```

**Constraints:**

- `1 <= q <= p <= 1000`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def mirrorReflection(self, p: int, q: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int mirrorReflection(int p, int q) {
        
    }
};
```
