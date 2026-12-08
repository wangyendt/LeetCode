---
id: "LCR 148"
slug: "zhan-de-ya-ru-dan-chu-xu-lie-lcof"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array","simulation"]
ac_rate: 61.1856121057183
likes: 491
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/zhan-de-ya-ru-dan-chu-xu-lie-lcof/"
leetcode_com_url: "https://leetcode.com/problems/zhan-de-ya-ru-dan-chu-xu-lie-lcof/"
---

# LCR 148. 验证图书取出顺序

## 中文题目

现在图书馆有一堆图书需要放入书架，并且图书馆的书架是一种特殊的数据结构，只能按照 **一定** 的顺序 **放入** 和 **拿取** 书籍。

给定一个表示图书放入顺序的整数序列 `putIn`，请判断序列 `takeOut` 是否为按照正确的顺序拿取书籍的操作序列。你可以假设放入书架的所有书籍编号都不相同。

**示例 1：**

```
输入：putIn = [6,7,8,9,10,11], takeOut = [9,11,10,8,7,6]
输出：true
解释：我们可以按以下操作放入并拿取书籍：
push(6), push(7), push(8), push(9), pop() -> 9,
push(10), push(11),pop() -> 11,pop() -> 10, pop() -> 8, pop() -> 7, pop() -> 6
```

**示例 2：**

```
输入：putIn = [6,7,8,9,10,11], takeOut = [11,9,8,10,6,7]
输出：false
解释：6 不能在 7 之前取出。
```

**提示：**

- `0 <= putIn.length == takeOut.length <= 1000`
- `0 <= putIn[i], takeOut < 1000`
- `putIn` 是 `takeOut` 的排列。

注意：本题与主站 946 题相同：[https://leetcode.cn/problems/validate-stack-sequences/](https://leetcode.cn/problems/validate-stack-sequences/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def validateBookSequences(self, putIn: List[int], takeOut: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool validateBookSequences(vector<int>& putIn, vector<int>& takeOut) {
        
    }
};
```
