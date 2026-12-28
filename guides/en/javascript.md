# JavaScript array practice and keeping a zero score

[CodeTrail home](https://github.com/SiriZhao/code-trail/blob/showcase/README.md) · [Beginner guides](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/index.md) · [Lab book PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-en.pdf) · [中文](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/javascript.md)

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/javascript-join"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/javascript-en.png" width="100%" alt="CodeTrail · Does zero count? Add two counts, then test a fallback."></a>

**[Add two counts](https://sirizhao.github.io/code-trail/?lang=en#/practice/javascript-join)** · [Read and check yourself](https://sirizhao.github.io/code-trail/guides/en/javascript/) · [Download this image](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/javascript-en.png)

Start with a zero everyone agrees on. Then try a zero that’s easy to misinterpret.

## Nobody boards at the first stop

[Open Two stops in JavaScript](https://sirizhao.github.io/code-trail/?lang=en#/practice/javascript-join). Find `return 0` inside `function solve(a)` and replace it with the line below. Leave the rest of the program in place. It already converts the text input into numbers.

~~~js
return a[0] + a[1]
~~~

Enter `0 9` in **Custom input** and choose **Run**. Expect 9. Try `8 5` for 13. Check the examples, then submit. Look for **6/6**.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/javascript-join"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/javascript-join-en.png" width="100%" alt="The sum of two JavaScript array entries passes all six local cases"></a>

If you’ve tried `"8" + "5"` elsewhere, you may have seen the text `85`. Here `Number` already converted the pieces to numbers, so the plus sign adds them.

## Is a zero score the same as a missing score?

[Open the JavaScript fallback quiz](https://sirizhao.github.io/code-trail/learn/en/javascript/). A student earned zero. Predict each expression before reading on.

~~~js
0 || 60
0 ?? 60
~~~

`||` treats zero as false and picks 60. The `??` operator only falls back when the left side is `null` or `undefined`. The second line keeps zero. That’s the line the quiz asks about.

**Try an absence.** With `null` on the left, both expressions give 60. Before picking a rule for a real grade book, ask whether zero is an earned mark or a code for a missing score.

[Trace all three results](https://sirizhao.github.io/code-trail/?lang=en#/exams/javascript?task=pen-javascript-nullish) · [Does a zero-minute submission count?](https://sirizhao.github.io/code-trail/?lang=en#/practice/lab-javascript-duration)

---

[Next · What is a test case?](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/terms.md) · [Quiz cards](https://github.com/SiriZhao/code-trail/blob/showcase/cards-en.md) · [Subject list](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md)
