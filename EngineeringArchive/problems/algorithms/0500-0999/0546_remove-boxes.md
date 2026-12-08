---
id: "546"
slug: "remove-boxes"
difficulty: "Hard"
category: "Algorithms"
tags: ["memoization","array","dynamic-programming"]
ac_rate: 60.057515142260904
likes: 472
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/remove-boxes/"
leetcode_com_url: "https://leetcode.com/problems/remove-boxes/"
---

# 546. 移除盒子 / Remove Boxes

## 中文题目

给出一些不同颜色的盒子 `boxes` ，盒子的颜色由不同的正数表示。

你将经过若干轮操作去去掉盒子，直到所有的盒子都去掉为止。每一轮你可以移除具有相同颜色的连续 `k` 个盒子（`k >= 1`），这样一轮之后你将得到 `k * k` 个积分。

返回 *你能获得的最大积分和* 。

**示例 1：**

```
输入：boxes = [1,3,2,2,2,3,4,3,1]
输出：23
解释：
[1, 3, 2, 2, 2, 3, 4, 3, 1] 
----> [1, 3, 3, 4, 3, 1] (3*3=9 分) 
----> [1, 3, 3, 3, 1] (1*1=1 分) 
----> [1, 1] (3*3=9 分) 
----> [] (2*2=4 分)
```

**示例 2：**

```
输入：boxes = [1,1,1]
输出：9
```

**示例 3：**

```
输入：boxes = [1]
输出：1
```

**提示：**

- `1 <= boxes.length <= 100`
- `1 <= boxes[i] <= 100`

## English Statement

You are given several `boxes` with different colors represented by different positive numbers.

You may experience several rounds to remove boxes until there is no box left. Each time you can choose some continuous boxes with the same color (i.e., composed of `k` boxes, `k >= 1`), remove them and get `k * k` points.

Return *the maximum points you can get*.

**Example 1:**

```
Input: boxes = [1,3,2,2,2,3,4,3,1]
Output: 23
Explanation:
[1, 3, 2, 2, 2, 3, 4, 3, 1] 
----> [1, 3, 3, 4, 3, 1] (3*3=9 points) 
----> [1, 3, 3, 3, 1] (1*1=1 points) 
----> [1, 1] (3*3=9 points) 
----> [] (2*2=4 points)
```

**Example 2:**

```
Input: boxes = [1,1,1]
Output: 9
```

**Example 3:**

```
Input: boxes = [1]
Output: 1
```

**Constraints:**

- `1 <= boxes.length <= 100`
- `1 <= boxes[i] <= 100`

## Hints

_No hints available._

## Similar Questions

- [奇怪的打印机](https://leetcode.cn/problems/strange-printer/) (Hard)
- [分享 K 个糖果后独特口味的数量](https://leetcode.cn/problems/number-of-unique-flavors-after-sharing-k-candies/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def removeBoxes(self, boxes: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int removeBoxes(vector<int>& boxes) {
        
    }
};
```
