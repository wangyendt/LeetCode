---
id: "LCP 14"
slug: "qie-fen-shu-zu"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","math","dynamic-programming","number-theory"]
ac_rate: 26.66507519694438
likes: 66
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/qie-fen-shu-zu/"
leetcode_com_url: "https://leetcode.com/problems/qie-fen-shu-zu/"
---

# LCP 14. 切分数组

## 中文题目

给定一个整数数组 `nums` ，小李想将 `nums` 切割成若干个非空子数组，使得每个子数组最左边的数和最右边的数的最大公约数大于 1 。为了减少他的工作量，请求出最少可以切成多少个子数组。

**示例 1：**

> 输入：`nums = [2,3,3,2,3,3]`
>
> 输出：`2`
>
> 解释：最优切割为 \[2,3,3,2\] 和 \[3,3\] 。第一个子数组头尾数字的最大公约数为 2 ，第二个子数组头尾数字的最大公约数为 3 。

**示例 2：**

> 输入：`nums = [2,3,5,7]`
>
> 输出：`4`
>
> 解释：只有一种可行的切割：\[2\], \[3\], \[5\], \[7\]

**限制：**

- `1 <= nums.length <= 10^5`
- `2 <= nums[i] <= 10^6`

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def splitArray(self, nums: List[int]) -> int:
```

## C++ Starter Code

```cpp
class Solution {
public:
    int splitArray(vector<int>& nums) {

    }
};
```
