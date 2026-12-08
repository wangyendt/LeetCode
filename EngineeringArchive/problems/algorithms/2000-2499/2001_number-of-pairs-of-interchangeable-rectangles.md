---
id: "2001"
slug: "number-of-pairs-of-interchangeable-rectangles"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","math","counting","number-theory"]
ac_rate: 53.25412117319632
likes: 53
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-pairs-of-interchangeable-rectangles/"
leetcode_com_url: "https://leetcode.com/problems/number-of-pairs-of-interchangeable-rectangles/"
---

# 2001. 可互换矩形的组数 / Number of Pairs of Interchangeable Rectangles

## 中文题目

用一个下标从 **0** 开始的二维整数数组 `rectangles` 来表示 `n` 个矩形，其中 `rectangles[i] = [widthi, heighti]` 表示第 `i` 个矩形的宽度和高度。

如果两个矩形 `i` 和 `j`（`i < j`）的宽高比相同，则认为这两个矩形 **可互换** 。更规范的说法是，两个矩形满足 `widthi/heighti == widthj/heightj`（使用实数除法而非整数除法），则认为这两个矩形 **可互换** 。

计算并返回 `rectangles` 中有多少对 **可互换** 矩形。

**示例 1：**

```
输入：rectangles = [[4,8],[3,6],[10,20],[15,30]]
输出：6
解释：下面按下标（从 0 开始）列出可互换矩形的配对情况：
- 矩形 0 和矩形 1 ：4/8 == 3/6
- 矩形 0 和矩形 2 ：4/8 == 10/20
- 矩形 0 和矩形 3 ：4/8 == 15/30
- 矩形 1 和矩形 2 ：3/6 == 10/20
- 矩形 1 和矩形 3 ：3/6 == 15/30
- 矩形 2 和矩形 3 ：10/20 == 15/30
```

**示例 2：**

```
输入：rectangles = [[4,5],[7,8]]
输出：0
解释：不存在成对的可互换矩形。
```

**提示：**

- `n == rectangles.length`
- `1 <= n <= 105`
- `rectangles[i].length == 2`
- `1 <= widthi, heighti <= 105`

## English Statement

You are given `n` rectangles represented by a **0-indexed** 2D integer array `rectangles`, where `rectangles[i] = [widthi, heighti]` denotes the width and height of the `ith` rectangle.

Two rectangles `i` and `j` (`i < j`) are considered **interchangeable** if they have the **same** width-to-height ratio. More formally, two rectangles are **interchangeable** if `widthi/heighti == widthj/heightj` (using decimal division, not integer division).

Return *the **number** of pairs of **interchangeable** rectangles in* `rectangles`.

**Example 1:**

```
Input: rectangles = [[4,8],[3,6],[10,20],[15,30]]
Output: 6
Explanation: The following are the interchangeable pairs of rectangles by index (0-indexed):
- Rectangle 0 with rectangle 1: 4/8 == 3/6.
- Rectangle 0 with rectangle 2: 4/8 == 10/20.
- Rectangle 0 with rectangle 3: 4/8 == 15/30.
- Rectangle 1 with rectangle 2: 3/6 == 10/20.
- Rectangle 1 with rectangle 3: 3/6 == 15/30.
- Rectangle 2 with rectangle 3: 10/20 == 15/30.
```

**Example 2:**

```
Input: rectangles = [[4,5],[7,8]]
Output: 0
Explanation: There are no interchangeable pairs of rectangles.
```

**Constraints:**

- `n == rectangles.length`
- `1 <= n <= 105`
- `rectangles[i].length == 2`
- `1 <= widthi, heighti <= 105`

## Hints

- Store the rectangle height and width ratio in a hashmap.
- Traverse the ratios, and for each ratio, use the frequency of the ratio to add to the total pair count.

## Similar Questions

- [好数对的数目](https://leetcode.cn/problems/number-of-good-pairs/) (Easy)
- [统计一个数组中好对子的数目](https://leetcode.cn/problems/count-nice-pairs-in-an-array/) (Medium)
- [替换数组中的非互质数](https://leetcode.cn/problems/replace-non-coprime-numbers-in-array/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def interchangeableRectangles(self, rectangles: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long interchangeableRectangles(vector<vector<int>>& rectangles) {
        
    }
};
```
