---
id: "3030"
slug: "find-the-grid-of-region-average"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","matrix"]
ac_rate: 45.26013821880297
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-grid-of-region-average/"
leetcode_com_url: "https://leetcode.com/problems/find-the-grid-of-region-average/"
---

# 3030. 找出网格的区域平均强度 / Find the Grid of Region Average

## 中文题目

给你一个下标从 **0** 开始、大小为 `m x n` 的网格 `image` ，表示一个灰度图像，其中 `image[i][j]` 表示在范围 `[0..255]` 内的某个像素强度。另给你一个 **非负** 整数 `threshold` 。

如果 `image[a][b]` 和 `image[c][d]` 满足 `|a - c| + |b - d| == 1` ，则称这两个像素是 **相邻像素** 。

**区域** 是一个 `3 x 3` 的子网格，且满足区域中任意两个 **相邻** 像素之间，像素强度的 **绝对差**  **小于或等于** `threshold` 。

**区域** 内的所有像素都认为属于该区域，而一个像素 **可以** 属于 **多个** 区域。

你需要计算一个下标从 **0** 开始、大小为 `m x n` 的网格 `result` ，其中 `result[i][j]` 是 `image[i][j]` 所属区域的 **平均** 强度，**向下取整** 到最接近的整数。如果 `image[i][j]` 属于多个区域，`result[i][j]` 是这些区域的 **“取整后的平均强度”** 的 **平均值**，也 **向下取整** 到最接近的整数。如果 `image[i][j]` 不属于任何区域，则 `result[i][j]` **等于** `image[i][j]` 。

返回网格 `result` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2023/12/21/example0corrected.png)

```
输入：image = [[5,6,7,10],[8,9,10,10],[11,12,13,10]], threshold = 3
输出：[[9,9,9,9],[9,9,9,9],[9,9,9,9]]
解释：图像中存在两个区域，如图片中的阴影区域所示。第一个区域的平均强度为 9 ，而第二个区域的平均强度为 9.67 ，向下取整为 9 。两个区域的平均强度为 (9 + 9) / 2 = 9 。由于所有像素都属于区域 1 、区域 2 或两者，因此 result 中每个像素的强度都为 9 。
注意，在计算多个区域的平均值时使用了向下取整的值，因此使用区域 2 的平均强度 9 来进行计算，而不是 9.67 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2023/12/21/example1corrected.png)

```
输入：image = [[10,20,30],[15,25,35],[20,30,40],[25,35,45]], threshold = 12
输出：[[25,25,25],[27,27,27],[27,27,27],[30,30,30]]
解释：图像中存在两个区域，如图片中的阴影区域所示。第一个区域的平均强度为 25 ，而第二个区域的平均强度为 30 。两个区域的平均强度为 (25 + 30) / 2 = 27.5 ，向下取整为 27 。图像中第 0 行的所有像素属于区域 1 ，因此 result 中第 0 行的所有像素为 25 。同理，result 中第 3 行的所有像素为 30 。图像中第 1 行和第 2 行的像素属于区域 1 和区域 2 ，因此它们在 result 中的值为 27 。
```

**示例 3：**

```
输入：image = [[5,6,7],[8,9,10],[11,12,13]], threshold = 1
输出：[[5,6,7],[8,9,10],[11,12,13]]
解释：图像中不存在任何区域，因此对于所有像素，result[i][j] == image[i][j] 。
```

**提示：**

- `3 <= n, m <= 500`
- `0 <= image[i][j] <= 255`
- `0 <= threshold <= 255`

## English Statement

You are given `m x n` grid `image` which represents a grayscale image, where `image[i][j]` represents a pixel with intensity in the range `[0..255]`. You are also given a **non-negative** integer `threshold`.

Two pixels are **adjacent** if they share an edge.

A **region** is a `3 x 3` subgrid where the **absolute difference** in intensity between any two **adjacent** pixels is **less than or equal to** `threshold`.

All pixels in a region belong to that region, note that a pixel can belong to **multiple** regions.

You need to calculate a `m x n` grid `result`, where `result[i][j]` is the **average** intensity of the regions to which `image[i][j]` belongs, **rounded down** to the nearest integer. If `image[i][j]` belongs to multiple regions, `result[i][j]` is the **average** of the **rounded-down average** intensities of these regions, **rounded down** to the nearest integer. If `image[i][j]` does **not** belong to any region, `result[i][j]` is **equal to** `image[i][j]`.

Return the grid `result`.

**Example 1:**

**Input:** image = \[\[5,6,7,10\],\[8,9,10,10\],\[11,12,13,10\]\], threshold = 3

**Output:** \[\[9,9,9,9\],\[9,9,9,9\],\[9,9,9,9\]\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2023/12/21/example0corrected.png)

There are two regions as illustrated above. The average intensity of the first region is 9, while the average intensity of the second region is 9.67 which is rounded down to 9. The average intensity of both of the regions is (9 + 9) / 2 = 9. As all the pixels belong to either region 1, region 2, or both of them, the intensity of every pixel in the result is 9.

Please note that the rounded-down values are used when calculating the average of multiple regions, hence the calculation is done using 9 as the average intensity of region 2, not 9.67.

**Example 2:**

**Input:** image = \[\[10,20,30\],\[15,25,35\],\[20,30,40\],\[25,35,45\]\], threshold = 12

**Output:** \[\[25,25,25\],\[27,27,27\],\[27,27,27\],\[30,30,30\]\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2023/12/21/example1corrected.png)

There are two regions as illustrated above. The average intensity of the first region is 25, while the average intensity of the second region is 30. The average intensity of both of the regions is (25 + 30) / 2 = 27.5 which is rounded down to 27.

All the pixels in row 0 of the image belong to region 1, hence all the pixels in row 0 in the result are 25. Similarly, all the pixels in row 3 in the result are 30. The pixels in rows 1 and 2 of the image belong to region 1 and region 2, hence their assigned value is 27 in the result.

**Example 3:**

**Input:** image = \[\[5,6,7\],\[8,9,10\],\[11,12,13\]\], threshold = 1

**Output:** \[\[5,6,7\],\[8,9,10\],\[11,12,13\]\]

**Explanation:**

There is only one `3 x 3` subgrid, while it does not have the condition on difference of adjacent pixels, for example, the difference between `image[0][0]` and `image[1][0]` is `|5 - 8| = 3 > threshold = 1`. None of them belong to any valid regions, so the `result` should be the same as `image`.

**Constraints:**

- `3 <= n, m <= 500`
- `0 <= image[i][j] <= 255`
- `0 <= threshold <= 255`

## Hints

- Try all the `3 * 3` sub-grids to find all the regions.
- Keep two 2-D arrays `sum` and `num`, for each position `(x, y)` in a region, increase `sum[x][y]` by the average sum of the region and increase `num[x][y]` by `1`.
- For each position (x, y), `sum[x][y] / num[x][y]` is the answer. Note when `num[x][y] == 0`, we use the original value in `image` instead.

## Similar Questions

- [二维区域和检索 - 矩阵不可变](https://leetcode.cn/problems/range-sum-query-2d-immutable/) (Medium)
- [半径为 k 的子数组平均值](https://leetcode.cn/problems/k-radius-subarray-averages/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def resultGrid(self, image: List[List[int]], threshold: int) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> resultGrid(vector<vector<int>>& image, int threshold) {
        
    }
};
```
