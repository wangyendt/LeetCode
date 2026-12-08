---
id: "3248"
slug: "snake-in-matrix"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","string","simulation"]
ac_rate: 87.4869292436389
likes: 35
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/snake-in-matrix/"
leetcode_com_url: "https://leetcode.com/problems/snake-in-matrix/"
---

# 3248. 矩阵中的蛇 / Snake in Matrix

## 中文题目

大小为 `n x n` 的矩阵 `grid` 中有一条蛇。蛇可以朝 **四个可能的方向** 移动。矩阵中的每个单元格都使用位置进行标识： `grid[i][j] = (i * n) + j`。

蛇从单元格 0 开始，并遵循一系列命令移动。

给你一个整数 `n` 表示 `grid` 的大小，另给你一个字符串数组 `commands`，其中包括 `"UP"`、`"RIGHT"`、`"DOWN"` 和 `"LEFT"`。题目测评数据保证蛇在整个移动过程中将始终位于 `grid` 边界内。

返回执行 `commands` 后蛇所停留的最终单元格的位置。

**示例 1：**

**输入：**n = 2, commands = \["RIGHT","DOWN"\]

**输出：**3

**解释：**

|  |  |
| --- | --- |
| 0 | 1 |
| 2 | 3 |

|  |  |
| --- | --- |
| 0 | 1 |
| 2 | 3 |

|  |  |
| --- | --- |
| 0 | 1 |
| 2 | 3 |

**示例 2：**

**输入：**n = 3, commands = \["DOWN","RIGHT","UP"\]

**输出：**1

**解释：**

|  |  |  |
| --- | --- | --- |
| 0 | 1 | 2 |
| 3 | 4 | 5 |
| 6 | 7 | 8 |

|  |  |  |
| --- | --- | --- |
| 0 | 1 | 2 |
| 3 | 4 | 5 |
| 6 | 7 | 8 |

|  |  |  |
| --- | --- | --- |
| 0 | 1 | 2 |
| 3 | 4 | 5 |
| 6 | 7 | 8 |

|  |  |  |
| --- | --- | --- |
| 0 | 1 | 2 |
| 3 | 4 | 5 |
| 6 | 7 | 8 |

**提示：**

- `2 <= n <= 10`
- `1 <= commands.length <= 100`
- `commands` 仅由 `"UP"`、`"RIGHT"`、`"DOWN"` 和 `"LEFT"` 组成。
- 生成的测评数据确保蛇不会移动到矩阵的边界外。

## English Statement

There is a snake in an `n x n` matrix `grid` and can move in **four possible directions**. Each cell in the `grid` is identified by the position: `grid[i][j] = (i * n) + j`.

The snake starts at cell 0 and follows a sequence of commands.

You are given an integer `n` representing the size of the `grid` and an array of strings `commands` where each `command[i]` is either `"UP"`, `"RIGHT"`, `"DOWN"`, and `"LEFT"`. It's guaranteed that the snake will remain within the `grid` boundaries throughout its movement.

Return the position of the final cell where the snake ends up after executing `commands`.

**Example 1:**

**Input:** n = 2, commands = \["RIGHT","DOWN"\]

**Output:** 3

**Explanation:**

|  |  |
| --- | --- |
| 0 | 1 |
| 2 | 3 |

|  |  |
| --- | --- |
| 0 | 1 |
| 2 | 3 |

|  |  |
| --- | --- |
| 0 | 1 |
| 2 | 3 |

**Example 2:**

**Input:** n = 3, commands = \["DOWN","RIGHT","UP"\]

**Output:** 1

**Explanation:**

|  |  |  |
| --- | --- | --- |
| 0 | 1 | 2 |
| 3 | 4 | 5 |
| 6 | 7 | 8 |

|  |  |  |
| --- | --- | --- |
| 0 | 1 | 2 |
| 3 | 4 | 5 |
| 6 | 7 | 8 |

|  |  |  |
| --- | --- | --- |
| 0 | 1 | 2 |
| 3 | 4 | 5 |
| 6 | 7 | 8 |

|  |  |  |
| --- | --- | --- |
| 0 | 1 | 2 |
| 3 | 4 | 5 |
| 6 | 7 | 8 |

**Constraints:**

- `2 <= n <= 10`
- `1 <= commands.length <= 100`
- `commands` consists only of `"UP"`, `"RIGHT"`, `"DOWN"`, and `"LEFT"`.
- The input is generated such the snake will not move outside of the boundaries.

## Hints

- Try to update the row and column of the snake after each command.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def finalPositionOfSnake(self, n: int, commands: List[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int finalPositionOfSnake(int n, vector<string>& commands) {
        
    }
};
```
