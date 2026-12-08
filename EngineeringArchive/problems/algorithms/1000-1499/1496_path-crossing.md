---
id: "1496"
slug: "path-crossing"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string"]
ac_rate: 55.56215507214097
likes: 66
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/path-crossing/"
leetcode_com_url: "https://leetcode.com/problems/path-crossing/"
---

# 1496. 判断路径是否相交 / Path Crossing

## 中文题目

给你一个字符串 `path`，其中 `path[i]` 的值可以是 `'N'`、`'S'`、`'E'` 或者 `'W'`，分别表示向北、向南、向东、向西移动一个单位。

你从二维平面上的原点 `(0, 0)` 处开始出发，按 `path` 所指示的路径行走。

如果路径在任何位置上与自身相交，也就是走到之前已经走过的位置，请返回 `true` ；否则，返回 `false` 。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/06/28/screen-shot-2020-06-10-at-123929-pm.png)

```
输入：path = "NES"
输出：false 
解释：该路径没有在任何位置相交。
```

**示例 2：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/06/28/screen-shot-2020-06-10-at-123843-pm.png)

```
输入：path = "NESWW"
输出：true
解释：该路径经过原点两次。
```

**提示：**

- `1 <= path.length <= 104`
- `path[i]` 为 `'N'`、`'S'`、`'E'` 或 `'W'`

## English Statement

Given a string `path`, where `path[i] = 'N'`, `'S'`, `'E'` or `'W'`, each representing moving one unit north, south, east, or west, respectively. You start at the origin `(0, 0)` on a 2D plane and walk on the path specified by `path`.

Return `true` *if the path crosses itself at any point, that is, if at any time you are on a location you have previously visited*. Return `false` otherwise.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/06/10/screen-shot-2020-06-10-at-123929-pm.png)

```
Input: path = "NES"
Output: false 
Explanation: Notice that the path doesn't cross any point more than once.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/06/10/screen-shot-2020-06-10-at-123843-pm.png)

```
Input: path = "NESWW"
Output: true
Explanation: Notice that the path visits the origin twice.
```

**Constraints:**

- `1 <= path.length <= 104`
- `path[i]` is either `'N'`, `'S'`, `'E'`, or `'W'`.

## Hints

- Simulate the process while keeping track of visited points.
- Use a set to store previously visited points.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isPathCrossing(self, path: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isPathCrossing(string path) {
        
    }
};
```
