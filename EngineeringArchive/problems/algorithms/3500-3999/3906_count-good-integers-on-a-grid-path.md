---
id: "3906"
slug: "count-good-integers-on-a-grid-path"
difficulty: "Hard"
category: "Algorithms"
tags: ["dynamic-programming"]
ac_rate: 58.108686350021394
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-good-integers-on-a-grid-path/"
leetcode_com_url: "https://leetcode.com/problems/count-good-integers-on-a-grid-path/"
---

# 3906. 统计网格路径中好整数的数目 / Count Good Integers on a Grid Path

## 中文题目

给你两个整数 `l` 和 `r`，以及一个由 **恰好** 三个 `'D'` 字符和三个 `'R'` 字符组成的字符串 `directions`。

对于范围 `[l, r]`（包含边界）内的每个整数 `x`，执行以下步骤：

1. 如果 `x` 的位数少于 16 位，请在其左侧填充 **前导零** ，使其成为 16 位的字符串。
2. 将这 16 个数字以 **行优先** 的顺序放入一个 `4 × 4` 的网格中（前 4 个数字从左到右构成第一行，接下来的 4 个数字构成第二行，依此类推）。
3. 从**左上角**单元格（`row = 0`，`column = 0`）开始，按顺序应用 `directions` 中的 6 个字符：

   - `'D'` 使行数加 1。
   - `'R'` 使列数加 1。
4. 记录沿路径访问的数字序列（包括起始单元格），生成一个长度为 7 的序列。

如果记录的序列是 **非递减** 的，则认为整数 `x` 是一个 **好** 整数。

返回一个整数，表示在范围 `[l, r]` 内好整数的数量。

**示例 1：**

**输入：** l = 8, r = 10, directions = "DDDRRR"

**输出：** 2

**解释：**

`x = 8` 的网格：

|  |  |  |  |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 8 |

- 路径：`(0,0) → (1,0) → (2,0) → (3,0) → (3,1) → (3,2) → (3,3)`
- 访问的数字序列为 `[0, 0, 0, 0, 0, 0, 8]`。
- 由于访问的数字序列是非递减的，因此 8 是一个好整数。

`x = 9` 的网格：

|  |  |  |  |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 9 |

- 访问的数字序列为 `[0, 0, 0, 0, 0, 0, 9]`。
- 由于访问的数字序列是非递减的，因此 9 是一个好整数。

`x = 10` 的网格：

|  |  |  |  |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 |

- 访问的数字序列为 `[0, 0, 0, 0, 0, 1, 0]`。
- 由于访问的数字序列不是非递减的，因此 10 不是一个好整数。
- 因此，只有 8 和 9 是好整数，在该范围内总共有 2 个好整数。

**示例 2：**

**输入：** l = 123456789, r = 123456790, directions = "DDRRDR"

**输出：** 1

**解释：**

`x = 123456789` 的网格：

|  |  |  |  |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 1 |
| 2 | 3 | 4 | 5 |
| 6 | 7 | 8 | 9 |

- 路径：`(0,0) → (1,0) → (2,0) → (2,1) → (2,2) → (3,2) → (3,3)`
- 访问的数字序列为 `[0, 0, 2, 3, 4, 8, 9]`。
- 由于访问的数字序列是非递减的，因此 123456789 是一个好整数。

`x = 123456790` 的网格：

|  |  |  |  |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 1 |
| 2 | 3 | 4 | 5 |
| 6 | 7 | 9 | 0 |

- 访问的数字序列为 `[0, 0, 2, 3, 4, 9, 0]`。
- 由于访问的数字序列不是非递减的，因此 123456790 不是一个好整数。
- 因此，只有 123456789 是好整数，在该范围内总共有 1 个好整数。

**示例 3：**

**输入：** l = 1288561398769758, r = 1288561398769758, directions = "RRRDDD"

**输出：** 0

**解释：**

`x = 1288561398769758` 的网格：

|  |  |  |  |
| --- | --- | --- | --- |
| 1 | 2 | 8 | 8 |
| 5 | 6 | 1 | 3 |
| 9 | 8 | 7 | 6 |
| 9 | 7 | 5 | 8 |

- 路径：`(0,0) → (0,1) → (0,2) → (0,3) → (1,3) → (2,3) → (3,3)`
- 访问的数字序列为 `[1, 2, 8, 8, 3, 6, 8]`。
- 由于访问的数字序列不是非递减的，因此 1288561398769758 不是一个好整数。
- 没有好整数，在该范围内总共有 0 个好整数。

**提示：**

- `1 <= l <= r <= 9 × 1015`
- `directions.length == 6`
- `directions` 由 **恰好** 三个 `'D'` 字符和三个 `'R'` 字符组成。

## English Statement

You are given two integers `l` and `r`, and a string `directions` consisting of **exactly** three `'D'` characters and three `'R'` characters.

For each integer `x` in the range `[l, r]` (inclusive), perform the following steps:

1. If `x` has fewer than 16 digits, pad it on the left with **leading zeros** to obtain a 16-digit string.
2. Place the 16 digits into a `4 × 4` grid in **row-major** order (the first 4 digits form the first row from left to right, the next 4 digits form the second row, and so on).
3. Starting at the **top-left** cell (`row = 0`, `column = 0`), apply the 6 characters of `directions` in order:

   - `'D'` increments the row by 1.
   - `'R'` increments the column by 1.
4. Record the sequence of digits visited along the path (including the starting cell), producing a sequence of length 7.

The integer `x` is considered **good** if the recorded sequence is **non-decreasing**.

Return an integer representing the number of good integers in the range `[l, r]`.

**Example 1:**

**Input:** l = 8, r = 10, directions = "DDDRRR"

**Output:** 2

**Explanation:**

The grid for `x = 8`:

|  |  |  |  |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 8 |

- Path: `(0,0) → (1,0) → (2,0) → (3,0) → (3,1) → (3,2) → (3,3)`
- The sequence of digits visited is `[0, 0, 0, 0, 0, 0, 8]`.
- As the sequence of digits visited is non-decreasing, 8 is a good integer.

The grid for `x = 9`:

|  |  |  |  |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 9 |

- The sequence of digits visited is `[0, 0, 0, 0, 0, 0, 9]`.
- As the sequence of digits visited is non-decreasing, 9 is a good integer.

The grid for `x = 10`:

|  |  |  |  |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 |

- The sequence of digits visited is `[0, 0, 0, 0, 0, 1, 0]`.
- As the sequence of digits visited is not non-decreasing, 10 is not a good integer.
- Hence, only 8 and 9 are good, giving a total of 2 good integers in the range.

**Example 2:**

**Input:** l = 123456789, r = 123456790, directions = "DDRRDR"

**Output:** 1

**Explanation:**

The grid for `x = 123456789`:

|  |  |  |  |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 1 |
| 2 | 3 | 4 | 5 |
| 6 | 7 | 8 | 9 |

- Path: `(0,0) → (1,0) → (2,0) → (2,1) → (2,2) → (3,2) → (3,3)`
- The sequence of digits visited is `[0, 0, 2, 3, 4, 8, 9]`.
- As the sequence of digits visited is non-decreasing, 123456789 is a good integer.

The grid for `x = 123456790`:

|  |  |  |  |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 1 |
| 2 | 3 | 4 | 5 |
| 6 | 7 | 9 | 0 |

- The sequence of digits visited is `[0, 0, 2, 3, 4, 9, 0]`.
- As the sequence of digits visited is not non-decreasing, 123456790 is not a good integer.
- Hence, only 123456789 is good, giving a total of 1 good integer in the range.

**Example 3:**

**Input:** l = 1288561398769758, r = 1288561398769758, directions = "RRRDDD"

**Output:** 0

**Explanation:**

The grid for `x = 1288561398769758`:

|  |  |  |  |
| --- | --- | --- | --- |
| 1 | 2 | 8 | 8 |
| 5 | 6 | 1 | 3 |
| 9 | 8 | 7 | 6 |
| 9 | 7 | 5 | 8 |

- Path: `(0,0) → (0,1) → (0,2) → (0,3) → (1,3) → (2,3) → (3,3)`
- The sequence of digits visited is `[1, 2, 8, 8, 3, 6, 8]`.
- ​​​​​​​As the sequence of digits visited is not non-decreasing, 1288561398769758 is not a good integer.
- No numbers are good, giving a total of 0 good integers in the range.

**Constraints:**

- `1 <= l <= r <= 9 × 1015`
- `directions.length == 6`
- `directions` consists of **exactly** three `'D'` characters and three `'R'` characters.

## Hints

- Simulate the path to get the 7 increasing indices; since moves are only down/right, the visited positions are in left-to-right digit order, so you only need to check those 7 digits are non-decreasing.
- Use digit dynamic programming with states `pos` (0..15), `tight` (0/1), `cnt` (how many path digits placed 0..7), and `prev` (previous path digit 0..9); when `pos` is a path index, require the chosen digit >= `prev` and advance `cnt`.
- Compute `f(N)` = count of good numbers <= `N` and return `f(r) - f(l-1)`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countGoodIntegersOnPath(self, l: int, r: int, directions: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countGoodIntegersOnPath(long long l, long long r, string directions) {
        
    }
};
```
