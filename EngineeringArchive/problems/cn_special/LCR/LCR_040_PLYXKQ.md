---
id: "LCR 040"
slug: "PLYXKQ"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","array","dynamic-programming","matrix","monotonic-stack"]
ac_rate: 59.19352443190257
likes: 104
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/PLYXKQ/"
leetcode_com_url: "https://leetcode.com/problems/PLYXKQ/"
---

# LCR 040. 最大矩形

## 中文题目

给定一个由 `0` 和 `1` 组成的矩阵 `matrix` ，找出只包含 `1` 的最大矩形，并返回其面积。

**注意：**此题 `matrix` 输入格式为一维 `01` 字符串数组。

**示例 1：**

![](https://assets.leetcode.com/uploads/2020/09/14/maximal.jpg)

```
输入：matrix = ["10100","10111","11111","10010"]
输出：6
解释：最大矩形如上图所示。
```

**示例 2：**

```
输入：matrix = []
输出：0
```

**示例 3：**

```
输入：matrix = ["0"]
输出：0
```

**示例 4：**

```
输入：matrix = ["1"]
输出：1
```

**示例 5：**

```
输入：matrix = ["00"]
输出：0
```

**提示：**

- `rows == matrix.length`
- `cols == matrix[0].length`
- `0 <= row, cols <= 200`
- `matrix[i][j]` 为 `'0'` 或 `'1'`

注意：本题与主站 85 题相同（输入参数格式不同）： [https://leetcode.cn/problems/maximal-rectangle/](https://leetcode.cn/problems/maximal-rectangle/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximalRectangle(self, matrix: List[str]) -> int:
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximalRectangle(vector<string>& matrix) {

    }
};
```
