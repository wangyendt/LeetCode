---
id: "LCR 183"
slug: "hua-dong-chuang-kou-de-zui-da-zhi-lcof"
difficulty: "Hard"
category: "Algorithms"
tags: ["queue","array","sliding-window","monotonic-queue","heap-priority-queue"]
ac_rate: 44.584478279668254
likes: 659
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/hua-dong-chuang-kou-de-zui-da-zhi-lcof/"
leetcode_com_url: "https://leetcode.com/problems/hua-dong-chuang-kou-de-zui-da-zhi-lcof/"
---

# LCR 183. 望远镜中最高的海拔

## 中文题目

科技馆内有一台虚拟观景望远镜，它可以用来观测特定纬度地区的地形情况。该纬度的海拔数据记于数组 `heights` ，其中 `heights[i]` 表示对应位置的海拔高度。请找出并返回望远镜视野范围 `limit` 内，可以观测到的最高海拔值。

**示例 1：**

```
输入：heights = [14,2,27,-5,28,13,39], limit = 3
输出：[27,27,28,28,39]
解释：
  滑动窗口的位置                最大值
---------------               -----
[14 2 27] -5 28 13 39          27
14 [2 27 -5] 28 13 39          27
14 2 [27 -5 28] 13 39          28
14 2 27 [-5 28 13] 39          28
14 2 27 -5 [28 13 39]          39
```

**提示：**

你可以假设输入总是有效的，在输入数组不为空的情况下：

- `1 <= limit <= heights.length`
- `-10000 <= heights[i] <= 10000`

注意：本题与主站 239 题相同：[https://leetcode.cn/problems/sliding-window-maximum/](https://leetcode.cn/problems/sliding-window-maximum/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxAltitude(self, heights: List[int], limit: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> maxAltitude(vector<int>& heights, int limit) {
        
    }
};
```
