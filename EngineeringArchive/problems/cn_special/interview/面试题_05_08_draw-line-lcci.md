---
id: "面试题 05.08"
slug: "draw-line-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["bit-manipulation","array","math"]
ac_rate: 53.7509713670871
likes: 31
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/draw-line-lcci/"
leetcode_com_url: "https://leetcode.com/problems/draw-line-lcci/"
---

# 面试题 05.08. 绘制直线 / Draw Line LCCI

## 中文题目

已知一个由像素点组成的单色屏幕，每行均有 `w` 个像素点，所有像素点初始为 `0`，左上角位置为 `(0,0)`。

现将每行的像素点按照「每 `32` 个像素点」为一组存放在一个 `int` 中，再依次存入长度为 `length` 的一维数组中。

我们将在屏幕上绘制一条从点 `(x1,y)` 到点 `(x2,y)` 的直线（即像素点修改为 `1`），请返回绘制过后的数组。

**注意：**

- 用例保证屏幕宽度 `w` 可被 32 整除（即一个 `int` 不会分布在两行上）

**示例 1：**

```
 输入：length = 1, w = 32, x1 = 30, x2 = 31, y = 0
 输出：[3]
 解释：在第 0 行的第 30 位到第 31 位画一条直线，屏幕二进制形式表示为 [00000000000000000000000000000011]，因此返回 [3]
```

**示例 2：**

```
 输入：length = 3, w = 96, x1 = 0, x2 = 95, y = 0
 输出：[-1, -1, -1]
 解释：由于二进制 11111111111111111111111111111111 的 int 类型代表 -1，因此返回 [-1,-1,-1]
```

**提示：**

- `1 <= length <= 10^5`
- `1 <= w <= 3 * 10^5`
- `0 <= x1 <= x2 < w`
- `0 <= y <= 10`

## English Statement

A monochrome screen is stored as a single array of int, allowing 32 consecutive pixels to be stored in one int. The screen has width `w`, where `w` is divisible by 32 (that is, no byte will be split across rows). The height of the screen, of course, can be derived from the length of the array and the width. Implement a function that draws a horizontal line from `(x1, y)` to `(x2, y)`.

Given the length of the array, the width of the array (in bit), start position `x1` (in bit) of the line, end position `x2` (in bit) of the line and the row number `y` of the line, return the array after drawing.

**Example1:**

```
 Input: length = 1, w = 32, x1 = 30, x2 = 31, y = 0
 Output: [3]
 Explanation: After drawing a line from (30, 0) to (31, 0), the screen becomes [0b000000000000000000000000000000011].
```

**Example2:**

```
 Input: length = 3, w = 96, x1 = 0, x2 = 95, y = 0
 Output: [-1, -1, -1]
```

## Hints

- 先试试简单解法。你能设置一个特定的“像素”吗？
- 当你画一条长线时，你会得到即将变成1的序列的全部字节。你可以一次性设置它吗？
- 那这条线的起点和终点呢？你需要单独设置这些像素，还是可以同时设置所有像素？
- 当x1和x2在同一个字节中时，你的代码能否处理这种情况。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def drawLine(self, length: int, w: int, x1: int, x2: int, y: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> drawLine(int length, int w, int x1, int x2, int y) {
        
    }
};
```
