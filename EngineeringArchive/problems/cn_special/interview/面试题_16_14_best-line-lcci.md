---
id: "面试题 16.14"
slug: "best-line-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["geometry","array","hash-table","math"]
ac_rate: 55.52432577126414
likes: 33
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/best-line-lcci/"
leetcode_com_url: "https://leetcode.com/problems/best-line-lcci/"
---

# 面试题 16.14. 最佳直线 / Best Line LCCI

## 中文题目

给定一个二维平面及平面上的 N 个点列表`Points`，其中第`i`个点的坐标为`Points[i]=[Xi,Yi]`。请找出一条直线，其通过的点的数目最多。

设穿过最多点的直线所穿过的全部点编号从小到大排序的列表为`S`，你仅需返回`[S[0],S[1]]`作为答案，若有多条直线穿过了相同数量的点，则选择`S[0]`值较小的直线返回，`S[0]`相同则选择`S[1]`值较小的直线返回。

**示例：**

```
输入： [[0,0],[1,1],[1,0],[2,0]]
输出： [0,2]
解释： 所求直线穿过的3个点的编号为[0,2,3]
```

**提示：**

- `2 <= len(Points) <= 300`
- `len(Points[i]) = 2`

## English Statement

Given a two-dimensional graph with points on it, find a line which passes the most number of points.

Assume all the points that passed by the line are stored in list `S` sorted by their number. You need to return `[S[0], S[1]]`, that is , two points that have smallest number. If there are more than one line that passes the most number of points, choose the one that has the smallest `S[0].` If there are more that one line that has the same `S[0]`, choose the one that has smallest `S[1]`.

**Example:**

```
Input:  [[0,0],[1,1],[1,0],[2,0]]
Output:  [0,2]
Explanation:  The numbers of points passed by the line are [0,2,3].
```

**Note:**

- `2 <= len(Points) <= 300`
- `len(Points[i]) = 2`

## Hints

- 有时，蛮力解法是相当好的办法。你能试试所有可能的直线吗？
- 你不能真的试遍世界上所有可能的无限长的线。但你知道一条“最好”的线必须至少相交两点。你能连接每对点吗？你可以检查每一条线是否是最优的吗？
- 你应该能得到O(N²)的解法。
- 你试过使用散列表吗?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def bestLine(self, points: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> bestLine(vector<vector<int>>& points) {
        
    }
};
```
