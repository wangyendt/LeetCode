---
id: "面试题 03.01"
slug: "three-in-one-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["stack","design","array"]
ac_rate: 54.4449858688237
likes: 83
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/three-in-one-lcci/"
leetcode_com_url: "https://leetcode.com/problems/three-in-one-lcci/"
---

# 面试题 03.01. 三合一 / Three in One LCCI

## 中文题目

三合一。描述如何只用一个数组来实现三个栈。

你应该实现`push(stackNum, value)`、`pop(stackNum)`、`isEmpty(stackNum)`、`peek(stackNum)`方法。`stackNum`表示栈下标，`value`表示压入的值。

构造函数会传入一个`stackSize`参数，代表每个栈的大小。

**示例 1：**

```
 输入：
["TripleInOne", "push", "push", "pop", "pop", "pop", "isEmpty"]
[[1], [0, 1], [0, 2], [0], [0], [0], [0]]
 输出：
[null, null, null, 1, -1, -1, true]
说明：当栈为空时`pop, peek`返回-1，当栈满时`push`不压入元素。
```

**示例 2：**

```
 输入：
["TripleInOne", "push", "push", "push", "pop", "pop", "pop", "peek"]
[[2], [0, 1], [0, 2], [0, 3], [0], [0], [0], [0]]
 输出：
[null, null, null, null, 2, 1, -1, -1]
```

**提示：**

- `0 <= stackNum <= 2`

## English Statement

Describe how you could use a single array to implement three stacks.

You should implement `push(stackNum, value)`、`pop(stackNum)`、`isEmpty(stackNum)`、`peek(stackNum)` methods. `stackNum `is the index of the stack. `value` is the value that pushed to the stack.

The constructor requires a `stackSize` parameter, which represents the size of each stack.

**Example1:**

```
 Input: 
["TripleInOne", "push", "push", "pop", "pop", "pop", "isEmpty"]
[[1], [0, 1], [0, 2], [0], [0], [0], [0]]
 Output: 
[null, null, null, 1, -1, -1, true]
Explanation: When the stack is empty, `pop, peek` return -1. When the stack is full, `push` does nothing.
```

**Example2:**

```
 Input: 
["TripleInOne", "push", "push", "push", "pop", "pop", "pop", "peek"]
[[2], [0, 1], [0, 2], [0, 3], [0], [0], [0], [0]]
 Output: 
[null, null, null, null, 2, 1, -1, -1]
```

## Hints

- 栈只是一个数据结构，其中最近添加的元素首先被删除。你能用一个数组来模拟单个栈吗？请记住，有很多可能的解法且每个解法都有其利弊。
- 我们可以通过将数组的前三分之一分配到第一个栈、第二个三分之一分配到第二个栈、最后的第三个三分之一分配到第三个栈，来模拟数组中的三个栈。然而，实际上某个栈可能比其他的大得多。能更灵活地分配吗？
- 如果你想考虑灵活划分，可以移动栈。你能保证使用所有可用的容量吗？
- 试着把数组看作是循环的，这样数组的结尾就“环绕”到了数组的开始部分。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class TripleInOne:

    def __init__(self, stackSize: int):
        

    def push(self, stackNum: int, value: int) -> None:
        

    def pop(self, stackNum: int) -> int:
        

    def peek(self, stackNum: int) -> int:
        

    def isEmpty(self, stackNum: int) -> bool:
        


# Your TripleInOne object will be instantiated and called as such:
# obj = TripleInOne(stackSize)
# obj.push(stackNum,value)
# param_2 = obj.pop(stackNum)
# param_3 = obj.peek(stackNum)
# param_4 = obj.isEmpty(stackNum)
```

## C++ Starter Code

```cpp
class TripleInOne {
public:
    TripleInOne(int stackSize) {
        
    }
    
    void push(int stackNum, int value) {
        
    }
    
    int pop(int stackNum) {
        
    }
    
    int peek(int stackNum) {
        
    }
    
    bool isEmpty(int stackNum) {
        
    }
};

/**
 * Your TripleInOne object will be instantiated and called as such:
 * TripleInOne* obj = new TripleInOne(stackSize);
 * obj->push(stackNum,value);
 * int param_2 = obj->pop(stackNum);
 * int param_3 = obj->peek(stackNum);
 * bool param_4 = obj->isEmpty(stackNum);
 */
```
