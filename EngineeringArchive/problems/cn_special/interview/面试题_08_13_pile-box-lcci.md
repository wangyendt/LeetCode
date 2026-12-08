---
id: "面试题 08.13"
slug: "pile-box-lcci"
difficulty: "Hard"
category: "LCCI"
tags: ["array","dynamic-programming","sorting"]
ac_rate: 51.34289112877982
likes: 104
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/pile-box-lcci/"
leetcode_com_url: "https://leetcode.com/problems/pile-box-lcci/"
---

# 面试题 08.13. 堆箱子 / Pile Box LCCI

## 中文题目

堆箱子。给你一堆n个箱子，箱子宽 wi、深 di、高 hi。箱子不能翻转，将箱子堆起来时，下面箱子的宽度、高度和深度必须大于上面的箱子。实现一种方法，搭出最高的一堆箱子。箱堆的高度为每个箱子高度的总和。

输入使用数组`[wi, di, hi]`表示每个箱子。

**示例 1：**

```
 输入：box = [[1, 1, 1], [2, 2, 2], [3, 3, 3]]
 输出：6
```

**示例 2：**

```
 输入：box = [[1, 1, 1], [2, 3, 4], [2, 6, 7], [3, 4, 5]]
 输出：10
```

**提示:**

1. 箱子的数目不大于3000个。

## English Statement

You have a stack of n boxes, with widths wi, depths di, and heights hi. The boxes cannot be rotated and can only be stacked on top of one another if each box in the stack is strictly larger than the box above it in width, height, and depth. Implement a method to compute the height of the tallest possible stack. The height of a stack is the sum of the heights of each box.

The input use `[wi, di, hi]` to represents each box.

**Example1:**

```
 Input: box = [[1, 1, 1], [2, 2, 2], [3, 3, 3]]
 Output: 6
```

**Example2:**

```
 Input: box = [[1, 1, 1], [2, 3, 4], [2, 6, 7], [3, 4, 5]]
 Output: 10
```

**Note:**

1. `box.length <= 3000`

## Hints

- 排列箱子会有什么帮助吗？
- 我们可以按任一维度对箱子从大到小进行排序。这样我们会有箱子某一维度的局部顺序，在数组中后面的箱子必须出现在数组中前面的箱子之前。
- 试着把它分解成子问题。
- 想想你必须做出的第一个决定。第一个决定是哪个箱子在底部。
- 一旦我们选择了底部的箱子，就需要选择第二个箱子，然后是第三个。
- 实现一个基本的递归算法之后，你要考虑是否可以优化它。其中有重复的子问题吗？
- 或者，我们可以考虑重复的选择：第一个箱子要放上去吗？第二个箱子要放上去吗？如此反复。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def pileBox(self, box: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int pileBox(vector<vector<int>>& box) {
        
    }
};
```
