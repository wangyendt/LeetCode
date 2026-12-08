---
id: "497"
slug: "random-point-in-non-overlapping-rectangles"
difficulty: "Medium"
category: "Algorithms"
tags: ["reservoir-sampling","array","math","binary-search","ordered-set","prefix-sum","randomized"]
ac_rate: 42.618150098133896
likes: 163
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/random-point-in-non-overlapping-rectangles/"
leetcode_com_url: "https://leetcode.com/problems/random-point-in-non-overlapping-rectangles/"
---

# 497. 非重叠矩形中的随机点 / Random Point in Non-overlapping Rectangles

## 中文题目

给定一个由非重叠的轴对齐矩形的数组 `rects` ，其中 `rects[i] = [ai, bi, xi, yi]` 表示 `(ai, bi)` 是第 `i` 个矩形的左下角点，`(xi, yi)` 是第 `i` 个矩形的右上角点。设计一个算法来随机挑选一个被某一矩形覆盖的整数点。矩形周长上的点也算做是被矩形覆盖。所有满足要求的点必须等概率被返回。

在给定的矩形覆盖的空间内的任何整数点都有可能被返回。

**请注意** ，整数点是具有整数坐标的点。

实现 `Solution` 类:

- `Solution(int[][] rects)` 用给定的矩形数组 `rects` 初始化对象。
- `int[] pick()` 返回一个随机的整数点 `[u, v]` 在给定的矩形所覆盖的空间内。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/07/24/lc-pickrandomrec.jpg)

```
输入: 
["Solution", "pick", "pick", "pick", "pick", "pick"]
[[[[-2, -2, 1, 1], [2, 2, 4, 6]]], [], [], [], [], []]
输出: 
[null, [1, -2], [1, -1], [-1, -2], [-2, -2], [0, 0]]

解释：
Solution solution = new Solution([[-2, -2, 1, 1], [2, 2, 4, 6]]);
solution.pick(); // 返回 [1, -2]
solution.pick(); // 返回 [1, -1]
solution.pick(); // 返回 [-1, -2]
solution.pick(); // 返回 [-2, -2]
solution.pick(); // 返回 [0, 0]
```

**提示：**

- `1 <= rects.length <= 100`
- `rects[i].length == 4`
- `-109 <= ai < xi <= 109`
- `-109 <= bi < yi <= 109`
- `xi - ai <= 2000`
- `yi - bi <= 2000`
- 所有的矩形不重叠。
- `pick` 最多被调用 `104` 次。

## English Statement

You are given an array of non-overlapping axis-aligned rectangles `rects` where `rects[i] = [ai, bi, xi, yi]` indicates that `(ai, bi)` is the bottom-left corner point of the `ith` rectangle and `(xi, yi)` is the top-right corner point of the `ith` rectangle. Design an algorithm to pick a random integer point inside the space covered by one of the given rectangles. A point on the perimeter of a rectangle is included in the space covered by the rectangle.

Any integer point inside the space covered by one of the given rectangles should be equally likely to be returned.

**Note** that an integer point is a point that has integer coordinates.

Implement the `Solution` class:

- `Solution(int[][] rects)` Initializes the object with the given rectangles `rects`.
- `int[] pick()` Returns a random integer point `[u, v]` inside the space covered by one of the given rectangles.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/07/24/lc-pickrandomrec.jpg)

```
Input
["Solution", "pick", "pick", "pick", "pick", "pick"]
[[[[-2, -2, 1, 1], [2, 2, 4, 6]]], [], [], [], [], []]
Output
[null, [1, -2], [1, -1], [-1, -2], [-2, -2], [0, 0]]

Explanation
Solution solution = new Solution([[-2, -2, 1, 1], [2, 2, 4, 6]]);
solution.pick(); // return [1, -2]
solution.pick(); // return [1, -1]
solution.pick(); // return [-1, -2]
solution.pick(); // return [-2, -2]
solution.pick(); // return [0, 0]
```

**Constraints:**

- `1 <= rects.length <= 100`
- `rects[i].length == 4`
- `-109 <= ai < xi <= 109`
- `-109 <= bi < yi <= 109`
- `xi - ai <= 2000`
- `yi - bi <= 2000`
- All the rectangles do not overlap.
- At most `104` calls will be made to `pick`.

## Hints

_No hints available._

## Similar Questions

- [按权重随机选择](https://leetcode.cn/problems/random-pick-with-weight/) (Medium)
- [在圆内随机生成点](https://leetcode.cn/problems/generate-random-point-in-a-circle/) (Medium)

## Python3 Starter Code

```python
class Solution:

    def __init__(self, rects: list[list[int]]):
        

    def pick(self) -> list[int]:
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(rects)
# param_1 = obj.pick()
```

## C++ Starter Code

```cpp
class Solution {
public:
    Solution(vector<vector<int>>& rects) {
        
    }
    
    vector<int> pick() {
        
    }
};

/**
 * Your Solution object will be instantiated and called as such:
 * Solution* obj = new Solution(rects);
 * vector<int> param_1 = obj->pick();
 */
```
