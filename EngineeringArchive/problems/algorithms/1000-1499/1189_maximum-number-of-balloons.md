---
id: "1189"
slug: "maximum-number-of-balloons"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string","counting"]
ac_rate: 69.23679269627428
likes: 162
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-balloons/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-balloons/"
---

# 1189. “气球” 的最大数量 / Maximum Number of Balloons

## 中文题目

给你一个字符串 `text`，你需要使用 `text` 中的字母来拼凑尽可能多的单词 **"balloon"（气球）**。

字符串 `text` 中的每个字母最多只能被使用一次。请你返回最多可以拼凑出多少个单词 **"balloon"**。

**示例 1：**

**![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/09/14/1536_ex1_upd.jpeg)**

```
输入：text = "nlaebolko"
输出：1
```

**示例 2：**

**![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/09/14/1536_ex2_upd.jpeg)**

```
输入：text = "loonbalxballpoon"
输出：2
```

**示例 3：**

```
输入：text = "leetcode"
输出：0
```

**提示：**

- `1 <= text.length <= 104`
- `text` 全部由小写英文字母组成

**注意：**本题与 [2287. 重排字符形成目标字符串](https://leetcode.cn/problems/rearrange-characters-to-make-target-string/) 相同。

## English Statement

Given a string `text`, you want to use the characters of `text` to form as many instances of the word **"balloon"** as possible.

You can use each character in `text` **at most once**. Return the maximum number of instances that can be formed.

**Example 1:**

**![](https://assets.leetcode.com/uploads/2019/09/05/1536_ex1_upd.JPG)**

```
Input: text = "nlaebolko"
Output: 1
```

**Example 2:**

**![](https://assets.leetcode.com/uploads/2019/09/05/1536_ex2_upd.JPG)**

```
Input: text = "loonbalxballpoon"
Output: 2
```

**Example 3:**

```
Input: text = "leetcode"
Output: 0
```

**Constraints:**

- `1 <= text.length <= 104`
- `text` consists of lower case English letters only.

**Note:** This question is the same as [2287: Rearrange Characters to Make Target String.](https://leetcode.com/problems/rearrange-characters-to-make-target-string/description/)

## Hints

- Count the frequency of letters in the given string.
- Find the letter than can make the minimum number of instances of the word "balloon".

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxNumberOfBalloons(string text) {
        
    }
};
```
