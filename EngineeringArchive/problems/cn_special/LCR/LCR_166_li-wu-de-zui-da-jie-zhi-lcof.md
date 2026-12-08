---
id: "LCR 166"
slug: "li-wu-de-zui-da-jie-zhi-lcof"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 69.39847985459087
likes: 567
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/li-wu-de-zui-da-jie-zhi-lcof/"
leetcode_com_url: "https://leetcode.com/problems/li-wu-de-zui-da-jie-zhi-lcof/"
---

# LCR 166. 珠宝的最高价值

## 中文题目

现有一个记作二维矩阵 `frame` 的珠宝架，其中 `frame[i][j]` 为该位置珠宝的价值。拿取珠宝的规则为：

- 只能从架子的左上角开始拿珠宝
- 每次可以移动到右侧或下侧的相邻位置
- 到达珠宝架子的右下角时，停止拿取

注意：珠宝的价值都是大于 0 的。除非这个架子上没有任何珠宝，比如 `frame = [[0]]`。

**示例 1：**

```
输入：frame = [[1,3,1],[1,5,1],[4,2,1]]
输出：12
解释：路径 1→3→5→2→1 可以拿到最高价值的珠宝
```

**提示：**

- `0 < frame.length <= 200`
- `0 < frame[0].length <= 200`

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def jewelleryValue(self, frame: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int jewelleryValue(vector<vector<int>>& frame) {
        
    }
};
```
