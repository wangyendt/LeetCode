---
id: "1286"
slug: "iterator-for-combination"
difficulty: "Medium"
category: "Algorithms"
tags: ["design","string","backtracking","iterator"]
ac_rate: 68.58551578408145
likes: 86
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/iterator-for-combination/"
leetcode_com_url: "https://leetcode.com/problems/iterator-for-combination/"
---

# 1286. 字母组合迭代器 / Iterator for Combination

## 中文题目

请你设计一个迭代器类 `CombinationIterator` ，包括以下内容：

- `CombinationIterator(string characters, int combinationLength)` 一个构造函数，输入参数包括：用一个 **有序且字符唯一** 的字符串 `characters`（该字符串只包含小写英文字母）和一个数字 `combinationLength` 。
- 函数 *`next()`* ，按 **字典序** 返回长度为 `combinationLength` 的下一个字母组合。
- 函数 *`hasNext()`* ，只有存在长度为 `combinationLength` 的下一个字母组合时，才返回 `true`

**示例 1：**

```
输入:
["CombinationIterator", "next", "hasNext", "next", "hasNext", "next", "hasNext"]
[["abc", 2], [], [], [], [], [], []]
输出：
[null, "ab", true, "ac", true, "bc", false]
解释：
CombinationIterator iterator = new CombinationIterator("abc", 2); // 创建迭代器 iterator
iterator.next(); // 返回 "ab"
iterator.hasNext(); // 返回 true
iterator.next(); // 返回 "ac"
iterator.hasNext(); // 返回 true
iterator.next(); // 返回 "bc"
iterator.hasNext(); // 返回 false
```

**提示：**

- `1 <= combinationLength <= characters.length <= 15`
- `characters` 中每个字符都 **不同**
- 每组测试数据最多对 `next` 和 `hasNext` 调用 `104`次
- 题目保证每次调用函数 `next` 时都存在下一个字母组合。

## English Statement

Design the `CombinationIterator` class:

- `CombinationIterator(string characters, int combinationLength)` Initializes the object with a string `characters` of **sorted distinct** lowercase English letters and a number `combinationLength` as arguments.
- `next()` Returns the next combination of length `combinationLength` in **lexicographical order**.
- `hasNext()` Returns `true` if and only if there exists a next combination.

**Example 1:**

```
Input
["CombinationIterator", "next", "hasNext", "next", "hasNext", "next", "hasNext"]
[["abc", 2], [], [], [], [], [], []]
Output
[null, "ab", true, "ac", true, "bc", false]

Explanation
CombinationIterator itr = new CombinationIterator("abc", 2);
itr.next();    // return "ab"
itr.hasNext(); // return True
itr.next();    // return "ac"
itr.hasNext(); // return True
itr.next();    // return "bc"
itr.hasNext(); // return False
```

**Constraints:**

- `1 <= combinationLength <= characters.length <= 15`
- All the characters of `characters` are **unique**.
- At most `104` calls will be made to `next` and `hasNext`.
- It is guaranteed that all calls of the function `next` are valid.

## Hints

- Generate all combinations as a preprocessing.
- Use bit masking to generate all the combinations.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class CombinationIterator:

    def __init__(self, characters: str, combinationLength: int):
        

    def next(self) -> str:
        

    def hasNext(self) -> bool:
        


# Your CombinationIterator object will be instantiated and called as such:
# obj = CombinationIterator(characters, combinationLength)
# param_1 = obj.next()
# param_2 = obj.hasNext()
```

## C++ Starter Code

```cpp
class CombinationIterator {
public:
    CombinationIterator(string characters, int combinationLength) {
        
    }
    
    string next() {
        
    }
    
    bool hasNext() {
        
    }
};

/**
 * Your CombinationIterator object will be instantiated and called as such:
 * CombinationIterator* obj = new CombinationIterator(characters, combinationLength);
 * string param_1 = obj->next();
 * bool param_2 = obj->hasNext();
 */
```
