---
id: "LCR 038"
slug: "iIQa4I"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array","monotonic-stack"]
ac_rate: 74.72105903012292
likes: 112
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/iIQa4I/"
leetcode_com_url: "https://leetcode.com/problems/iIQa4I/"
---

# LCR 038. 每日温度

## 中文题目

请根据每日 `气温` 列表 `temperatures` ，重新生成一个列表，要求其对应位置的输出为：要想观测到更高的气温，至少需要等待的天数。如果气温在这之后都不会升高，请在该位置用 `0` 来代替。

**示例 1：**

```
输入：temperatures = [73,74,75,71,69,72,76,73]
输出：[1,1,4,2,1,1,0,0]
```

**示例 2：**

```
输入：temperatures = [30,40,50,60]
输出：[1,1,1,0]
```

**示例 3：**

```
输入：temperatures = [30,60,90]
输出：[1,1,0]
```

**提示：**

- `1 <= temperatures.length <= 105`
- `30 <= temperatures[i] <= 100`

注意：本题与主站 739 题相同： [https://leetcode.cn/problems/daily-temperatures/](https://leetcode.cn/problems/daily-temperatures/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temperatures) {

    }
};
```
