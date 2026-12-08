---
id: "1115"
slug: "print-foobar-alternately"
difficulty: "Medium"
category: "Concurrency"
tags: ["concurrency"]
ac_rate: 60.159520907308284
likes: 228
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/print-foobar-alternately/"
leetcode_com_url: "https://leetcode.com/problems/print-foobar-alternately/"
---

# 1115. 交替打印 FooBar / Print FooBar Alternately

## 中文题目

给你一个类：

```
class FooBar {
  public void foo() {
    for (int i = 0; i < n; i++) {
      print("foo");
    }
  }

  public void bar() {
    for (int i = 0; i < n; i++) {
      print("bar");
    }
  }
}
```

两个不同的线程将会共用一个 `FooBar` 实例：

- 线程 A 将会调用 `foo()` 方法，而
- 线程 B 将会调用 `bar()` 方法

请设计修改程序，以确保 `"foobar"` 被输出 `n` 次。

**示例 1：**

```
输入：n = 1
输出："foobar"
解释：这里有两个线程被异步启动。其中一个调用 foo() 方法, 另一个调用 bar() 方法，"foobar" 将被输出一次。
```

**示例 2：**

```
输入：n = 2
输出："foobarfoobar"
解释："foobar" 将被输出两次。
```

**提示：**

- `1 <= n <= 1000`

## English Statement

Suppose you are given the following code:

```
class FooBar {
  public void foo() {
    for (int i = 0; i < n; i++) {
      print("foo");
    }
  }

  public void bar() {
    for (int i = 0; i < n; i++) {
      print("bar");
    }
  }
}
```

The same instance of `FooBar` will be passed to two different threads:

- thread `A` will call `foo()`, while
- thread `B` will call `bar()`.

Modify the given program to output `"foobar"` `n` times.

**Example 1:**

```
Input: n = 1
Output: "foobar"
Explanation: There are two threads being fired asynchronously. One of them calls foo(), while the other calls bar().
"foobar" is being output 1 time.
```

**Example 2:**

```
Input: n = 2
Output: "foobarfoobar"
Explanation: "foobar" is being output 2 times.
```

**Constraints:**

- `1 <= n <= 1000`

## Hints

_No hints available._

## Similar Questions

- [按序打印](https://leetcode.cn/problems/print-in-order/) (Easy)
- [打印零与奇偶数](https://leetcode.cn/problems/print-zero-even-odd/) (Medium)

## Python3 Starter Code

```python
class FooBar:
    def __init__(self, n):
        self.n = n


    def foo(self, printFoo: 'Callable[[], None]') -> None:
        
        for i in range(self.n):
            
            # printFoo() outputs "foo". Do not change or remove this line.
        	printFoo()


    def bar(self, printBar: 'Callable[[], None]') -> None:
        
        for i in range(self.n):
            
            # printBar() outputs "bar". Do not change or remove this line.
        	printBar()
```

## C++ Starter Code

```cpp
class FooBar {
private:
    int n;

public:
    FooBar(int n) {
        this->n = n;
    }

    void foo(function<void()> printFoo) {
        
        for (int i = 0; i < n; i++) {
            
        	// printFoo() outputs "foo". Do not change or remove this line.
        	printFoo();
        }
    }

    void bar(function<void()> printBar) {
        
        for (int i = 0; i < n; i++) {
            
        	// printBar() outputs "bar". Do not change or remove this line.
        	printBar();
        }
    }
};
```
