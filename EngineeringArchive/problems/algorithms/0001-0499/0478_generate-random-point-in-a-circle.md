---
id: "478"
slug: "generate-random-point-in-a-circle"
difficulty: "Medium"
category: "Algorithms"
tags: ["geometry","math","rejection-sampling","randomized"]
ac_rate: 48.980540799504006
likes: 179
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/generate-random-point-in-a-circle/"
leetcode_com_url: "https://leetcode.com/problems/generate-random-point-in-a-circle/"
---

# 478. 在圆内随机生成点 / Generate Random Point in a Circle

## 中文题目

给定圆的半径和圆心的位置，实现函数 `randPoint` ，在圆中产生均匀随机点。

实现 `Solution` 类:

- `Solution(double radius, double x_center, double y_center)` 用圆的半径 `radius` 和圆心的位置`  (x_center, y_center) ` 初始化对象
- `randPoint()` 返回圆内的一个随机点。圆周上的一点被认为在圆内。答案作为数组返回 `[x, y]` 。

**示例 1：**

```
输入: 
["Solution","randPoint","randPoint","randPoint"]
[[1.0, 0.0, 0.0], [], [], []]
输出: [null, [-0.02493, -0.38077], [0.82314, 0.38945], [0.36572, 0.17248]]
解释:
Solution solution = new Solution(1.0, 0.0, 0.0);
solution.randPoint ();//返回[-0.02493，-0.38077]
solution.randPoint ();//返回[0.82314,0.38945]
solution.randPoint ();//返回[0.36572,0.17248]
```

**提示：**

- `0 < radius <= 108`
- `-107 <= x_center, y_center <= 107`
- `randPoint` 最多被调用 `3 * 104` 次

## English Statement

Given the radius and the position of the center of a circle, implement the function `randPoint` which generates a uniform random point inside the circle.

Implement the `Solution` class:

- `Solution(double radius, double x_center, double y_center)` initializes the object with the radius of the circle `radius` and the position of the center `(x_center, y_center)`.
- `randPoint()` returns a random point inside the circle. A point on the circumference of the circle is considered to be in the circle. The answer is returned as an array `[x, y]`.

**Example 1:**

```
Input
["Solution", "randPoint", "randPoint", "randPoint"]
[[1.0, 0.0, 0.0], [], [], []]
Output
[null, [-0.02493, -0.38077], [0.82314, 0.38945], [0.36572, 0.17248]]

Explanation
Solution solution = new Solution(1.0, 0.0, 0.0);
solution.randPoint(); // return [-0.02493, -0.38077]
solution.randPoint(); // return [0.82314, 0.38945]
solution.randPoint(); // return [0.36572, 0.17248]
```

**Constraints:**

- `0 < radius <= 108`
- `-107 <= x_center, y_center <= 107`
- At most `3 * 104` calls will be made to `randPoint`.

## Hints

_No hints available._

## Similar Questions

- [非重叠矩形中的随机点](https://leetcode.cn/problems/random-point-in-non-overlapping-rectangles/) (Medium)

## Python3 Starter Code

```python
class Solution:

    def __init__(self, radius: float, x_center: float, y_center: float):
        

    def randPoint(self) -> list[float]:
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(radius, x_center, y_center)
# param_1 = obj.randPoint()
```

## C++ Starter Code

```cpp
class Solution {
public:
    Solution(double radius, double x_center, double y_center) {
        
    }
    
    vector<double> randPoint() {
        
    }
};

/**
 * Your Solution object will be instantiated and called as such:
 * Solution* obj = new Solution(radius, x_center, y_center);
 * vector<double> param_1 = obj->randPoint();
 */
```
