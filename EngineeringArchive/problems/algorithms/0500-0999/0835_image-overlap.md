---
id: "835"
slug: "image-overlap"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","matrix"]
ac_rate: 66.032337178672
likes: 129
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/image-overlap/"
leetcode_com_url: "https://leetcode.com/problems/image-overlap/"
---

# 835. 图像重叠 / Image Overlap

## 中文题目

给你两个图像 `img1` 和 `img2` ，两个图像的大小都是 `n x n` ，用大小相同的二进制正方形矩阵表示。二进制矩阵仅由若干 `0` 和若干 `1` 组成。

**转换** 其中一个图像，将所有的 `1` 向左，右，上，或下滑动任何数量的单位；然后把它放在另一个图像的上面。该转换的 **重叠** 是指两个图像 **都** 具有 `1` 的位置的数目。

请注意，转换 **不包括** 向任何方向旋转。越过矩阵边界的 `1` 都将被清除。

最大可能的重叠数量是多少？

**示例 1：**

![](https://assets.leetcode.com/uploads/2020/09/09/overlap1.jpg)

```
输入：img1 = [[1,1,0],[0,1,0],[0,1,0]], img2 = [[0,0,0],[0,1,1],[0,0,1]]
输出：3
解释：将 img1 向右移动 1 个单位，再向下移动 1 个单位。

两个图像都具有 1 的位置的数目是 3（用红色标识）。

```

**示例 2：**

```
输入：img1 = [[1]], img2 = [[1]]
输出：1
```

**示例 3：**

```
输入：img1 = [[0]], img2 = [[0]]
输出：0
```

**提示：**

- `n == img1.length == img1[i].length`
- `n == img2.length == img2[i].length`
- `1 <= n <= 30`
- `img1[i][j]` 为 `0` 或 `1`
- `img2[i][j]` 为 `0` 或 `1`

## English Statement

You are given two images, `img1` and `img2`, represented as binary, square matrices of size `n x n`. A binary matrix has only `0`s and `1`s as values.

We **translate** one image however we choose by sliding all the `1` bits left, right, up, and/or down any number of units. We then place it on top of the other image. We can then calculate the **overlap** by counting the number of positions that have a `1` in **both** images.

Note also that a translation does **not** include any kind of rotation. Any `1` bits that are translated outside of the matrix borders are erased.

Return *the largest possible overlap*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/09/09/overlap1.jpg)

```
Input: img1 = [[1,1,0],[0,1,0],[0,1,0]], img2 = [[0,0,0],[0,1,1],[0,0,1]]
Output: 3
Explanation: We translate img1 to right by 1 unit and down by 1 unit.

The number of positions that have a 1 in both images is 3 (shown in red).

```

**Example 2:**

```
Input: img1 = [[1]], img2 = [[1]]
Output: 1
```

**Example 3:**

```
Input: img1 = [[0]], img2 = [[0]]
Output: 0
```

**Constraints:**

- `n == img1.length == img1[i].length`
- `n == img2.length == img2[i].length`
- `1 <= n <= 30`
- `img1[i][j]` is either `0` or `1`.
- `img2[i][j]` is either `0` or `1`.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def largestOverlap(self, img1: list[list[int]], img2: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int largestOverlap(vector<vector<int>>& img1, vector<vector<int>>& img2) {
        
    }
};
```
