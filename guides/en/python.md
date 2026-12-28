# Python practice for beginners, from two inputs to six tests

[CodeTrail home](https://github.com/SiriZhao/code-trail/blob/showcase/README.md) · [Beginner guides](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/index.md) · [Lab book PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-en.pdf) · [中文](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/python.md)

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/python-read-1"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/python-en.png" width="100%" alt="CodeTrail · Why did only one pass? Try a bus ride, a list and a sum."></a>

**[Start with one blank](https://sirizhao.github.io/code-trail/?lang=en#/practice/python-read-1)** · [Read and check yourself](https://sirizhao.github.io/code-trail/guides/en/python/) · [Download this image](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/python-en.png)

These two exercises fit together. First, turn one line of text into two numbers. Next, use them in a calculation. You can finish the first exercise on a phone without typing.

## Fill a gap

Open [Unpack a line](https://sirizhao.github.io/code-trail/?lang=en#/practice/python-read-1). The goal is to print 12. The text `"7 5"` contains two digits separated by a space. Pick `split` and select **Check answer**.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/python-read-1"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/py-split-en.png" width="100%" alt="Feedback after choosing split to unpack two integers"></a>

`split()` separates the text at whitespace. `int` turns a piece into an integer. `map` applies the same conversion to each piece. The names `x` and `y` now hold 7 and 5. Their sum is 12. Would three spaces between the digits change the result?

## Write one line yourself

Open [Two stops](https://sirizhao.github.io/code-trail/?lang=en#/practice/python-join). An empty bus picks up two groups. Nobody gets off. The exercise already handles reading and printing. Find `return 0` below `def solve(a):`. Replace only that line with the second line below. Keep the four leading spaces.

~~~python
def solve(a):
    return a[0] + a[1]
~~~

The list `a` holds the passenger counts. Numbering starts at zero, so `a[1]` is the second count. Enter `8 5` under **Custom input**, choose **Run** and check for 13. Try `0 9` next.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/python-join"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/py-run-en.png" width="100%" alt="Custom input and output in Two stops"></a>

## Let a new pair of numbers test your idea

Choose **Run examples** and [check the two examples](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/py-examples-en.png). Now **Submit tests** and [compare the six passing cases](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/py-solved-en.png). A fixed `return 13` passes the first case, but the next one expects 9. The useful rule works even when the passengers change.

<details>
<summary>Do three spaces between the numbers matter?</summary>

With no argument, `split()` groups consecutive whitespace. It still splits `"7   5"` into two pieces. Add a third number, however, and you’ll have three pieces with only two names to put them in.

</details>

[Try One coupon per order](https://sirizhao.github.io/code-trail/?lang=en#/practice/python-voucher) · [See the week’s exercises](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/week.md)

---

[Next · Where is the error?](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/debugging.md) · [Quiz cards](https://github.com/SiriZhao/code-trail/blob/showcase/cards-en.md) · [Subject list](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md)
