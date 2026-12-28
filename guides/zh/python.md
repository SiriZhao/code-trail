# Python 入门练习，读入两个数并通过六组测试

[中文首页](https://github.com/SiriZhao/code-trail) · [新手指南](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/index.md) · [实验手册 PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-zh.pdf) · [English](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/python.md)

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/python-read-1"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/python-zh.png" width="100%" alt="CodeTrail 码途 · 为什么只过了 1 组？ 用两站客流学输入、列表与返回值"></a>

**[先填一个空](https://sirizhao.github.io/code-trail/?lang=zh#/practice/python-read-1)** · [图解与随堂小测](https://sirizhao.github.io/code-trail/guides/python/) · [下载本页分享图](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/python-zh.png)

这两道题练的是同一件事。先把一行文字变成两个数，再让计算机用这两个数做事。你可以只用手机完成第一道。

## 先做一道不用打字的题

打开[拆开一行数据](https://sirizhao.github.io/code-trail/?lang=zh#/practice/python-read-1)。目标是输出 12。空缺前面有 `"7 5"`，它是一段文字，两个数字中间有一个空格。选 `split`，点 **检查答案**。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/python-read-1"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/py-split-zh.png" width="100%" alt="选择 split 后的解释，拆开一行并得到两个整数"></a>

`split()` 按空白把文字拆开，`int` 把每一份变成整数。`map` 把同一个转换用在每一份上。最后 `x` 拿到 7，`y` 拿到 5。两者相加就得到 12。想一想，中间有三个空格，结果会改变吗？

## 再写一行自己的代码

点[两站客流](https://sirizhao.github.io/code-trail/?lang=zh#/practice/python-join)。空车在两站接人，没有人下车。题目的程序已经处理了读写，只需找到 `def solve(a):` 下方的 `return 0`。把那一行改成下面第二行，保留四个空格的缩进。

~~~python
def solve(a):
    return a[0] + a[1]
~~~

`a` 是装着人数的列表。格子从 0 开始编号，所以第二站是 `a[1]`。在 **自定义输入** 写 `8 5`，点 **运行**。检查输出是不是 13，再用 `0 9` 试一次。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/python-join"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/py-run-zh.png" width="100%" alt="两站客流的自定义输入与运行结果"></a>

## 让另一组数字检查你的想法

点 **运行样例**，核对[两组公开例子](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/py-examples-zh.png)。然后 **提交本地测试**，看看[六组全部通过的结果](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/py-solved-zh.png)。只写 `return 13` 能过第 1 组，但第 2 组期待 9。真正有用的规则要能应对人数变化。

<details>
<summary>数字中间的三个空格会影响结果吗？</summary>

不传参数的 `split()` 会把连续空白当作分隔符。`"7   5"` 仍会拆成两份。若多写一个数字，就会得到三份，原来只准备了 `x` 和 `y` 两个位置。

</details>

[继续练整单优惠](https://sirizhao.github.io/code-trail/?lang=zh#/practice/python-voucher) · [看第一周的题目顺序](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/week.md)

---

[下一页 · 报错先看哪一行？](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/debugging.md) · [自测卡](https://github.com/SiriZhao/code-trail/blob/showcase/cards-zh.md) · [全科目录](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md)
