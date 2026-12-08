---
id: "LCR 098"
slug: "2AoeFn"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","dynamic-programming","combinatorics"]
ac_rate: 75.18321409876113
likes: 66
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/2AoeFn/"
leetcode_com_url: "https://leetcode.com/problems/2AoeFn/"
---

# LCR 098. 不同路径

## 中文题目

一个机器人位于一个 `m x n` 网格的左上角 （起始点在下图中标记为 “Start” ）。

机器人每次只能向下或者向右移动一步。机器人试图达到网格的右下角（在下图中标记为 “Finish” ）。

问总共有多少条不同的路径？

**示例 1：**

![](https://assets.leetcode.com/uploads/2018/10/22/robot_maze.png)

```
输入：m = 3, n = 7
输出：28
```

**示例 2：**

```
输入：m = 3, n = 2
输出：3
解释：
从左上角开始，总共有 3 条路径可以到达右下角。
1. 向右 -> 向下 -> 向下
2. 向下 -> 向下 -> 向右
3. 向下 -> 向右 -> 向下
```

**示例 3：**

```
输入：m = 7, n = 3
输出：28
```

**示例 4：**

```
输入：m = 3, n = 3
输出：6
```

**提示：**

- `1 <= m, n <= 100`
- 题目数据保证答案小于等于 `2 * 109`

注意：本题与主站 62 题相同： [https://leetcode.cn/problems/unique-paths/](https://leetcode.cn/problems/unique-paths/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
```

## C++ Starter Code

```cpp
class Solution {
public:
    int uniquePaths(int m, int n) {

    }
};
```
