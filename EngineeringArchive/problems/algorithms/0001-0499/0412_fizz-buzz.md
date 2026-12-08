---
id: "412"
slug: "fizz-buzz"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","string","simulation"]
ac_rate: 70.16369997701561
likes: 371
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/fizz-buzz/"
leetcode_com_url: "https://leetcode.com/problems/fizz-buzz/"
---

# 412. Fizz Buzz

## 中文题目

给你一个整数 `n` ，返回一个字符串数组 `answer`（**下标从 1 开始**），其中：

- `answer[i] == "FizzBuzz"` 如果 `i` 同时是 `3` 和 `5` 的倍数。
- `answer[i] == "Fizz"` 如果 `i` 是 `3` 的倍数。
- `answer[i] == "Buzz"` 如果 `i` 是 `5` 的倍数。
- `answer[i] == i` （以字符串形式）如果上述条件全不满足。

**示例 1：**

```
输入：n = 3
输出：["1","2","Fizz"]
```

**示例 2：**

```
输入：n = 5
输出：["1","2","Fizz","4","Buzz"]
```

**示例 3：**

```
输入：n = 15
输出：["1","2","Fizz","4","Buzz","Fizz","7","8","Fizz","Buzz","11","Fizz","13","14","FizzBuzz"]
```

**提示：**

- `1 <= n <= 104`

## English Statement

Given an integer `n`, return *a string array* `answer` *(**1-indexed**) where*:

- `answer[i] == "FizzBuzz"` if `i` is divisible by `3` and `5`.
- `answer[i] == "Fizz"` if `i` is divisible by `3`.
- `answer[i] == "Buzz"` if `i` is divisible by `5`.
- `answer[i] == i` (as a string) if none of the above conditions are true.

**Example 1:**

```
Input: n = 3
Output: ["1","2","Fizz"]
```

**Example 2:**

```
Input: n = 5
Output: ["1","2","Fizz","4","Buzz"]
```

**Example 3:**

```
Input: n = 15
Output: ["1","2","Fizz","4","Buzz","Fizz","7","8","Fizz","Buzz","11","Fizz","13","14","FizzBuzz"]
```

**Constraints:**

- `1 <= n <= 104`

## Hints

_No hints available._

## Similar Questions

- [多线程 Fizz Buzz](https://leetcode.cn/problems/fizz-buzz-multithreaded/) (Medium)
- [根据规则将箱子分类](https://leetcode.cn/problems/categorize-box-according-to-criteria/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def fizzBuzz(self, n: int) -> List[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> fizzBuzz(int n) {
        
    }
};
```
