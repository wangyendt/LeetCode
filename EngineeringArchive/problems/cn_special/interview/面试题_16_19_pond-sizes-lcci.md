---
id: "面试题 16.19"
slug: "pond-sizes-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["depth-first-search","breadth-first-search","union-find","array","matrix"]
ac_rate: 67.87838972225263
likes: 176
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/pond-sizes-lcci/"
leetcode_com_url: "https://leetcode.com/problems/pond-sizes-lcci/"
---

# 面试题 16.19. 水域大小 / Pond Sizes LCCI

## 中文题目

你有一个用于表示一片土地的整数矩阵`land`，该矩阵中每个点的值代表对应地点的海拔高度。若值为0则表示水域。由垂直、水平或对角连接的水域为池塘。池塘的大小是指相连接的水域的个数。编写一个方法来计算矩阵中所有池塘的大小，返回值需要从小到大排序。

**示例：**

```
输入：
[
  [0,2,1,0],
  [0,1,0,1],
  [1,1,0,1],
  [0,1,0,1]
]
输出： [1,2,4]
```

**提示：**

- `0 < len(land) <= 1000`
- `0 < len(land[i]) <= 1000`

## English Statement

You have an integer matrix representing a plot of land, where the value at that loca­tion represents the height above sea level. A value of zero indicates water. A pond is a region of water connected vertically, horizontally, or diagonally. The size of the pond is the total number of connected water cells. Write a method to compute the sizes of all ponds in the matrix, the return values need to be sorted in ascending order.

**Example:**

```
Input: 
[
  [0,2,1,0],
  [0,1,0,1],
  [1,1,0,1],
  [0,1,0,1]
]
Output:  [1,2,4]
```

**Note:**

- `0 < len(land) <= 1000`
- `0 < len(land[i]) <= 1000`

## Hints

- 如果给你一个指代水的单元格的行和列，你如何找到所有相邻的水域？
- 尝试递归计算含水单元格的数目。
- 你如何确保不会再次访问相同的单元格？考虑一下图上的广度优先搜索或深度优先搜索是如何工作的。
- 你应该有一个算法，其在N×N矩阵上的时间复杂度是O(N2)。如果你的算法并非如此，请考虑是否错误地计算了时间复杂度，或者是否你的算法不是最优的。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def pondSizes(self, land: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> pondSizes(vector<vector<int>>& land) {
        
    }
};
```
