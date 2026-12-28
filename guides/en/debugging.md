# Debugging beginner code, from compiler errors to wrong answers

[CodeTrail home](https://github.com/SiriZhao/code-trail/blob/showcase/README.md) · [Beginner guides](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/index.md) · [Lab book PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-en.pdf) · [中文](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/debugging.md)

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/orig-sum-two-integers"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/debugging-en.png" width="100%" alt="CodeTrail · Where is the error? Find the first difference in a tiny test."></a>

**[Debug a sum](https://sirizhao.github.io/code-trail/?lang=en#/practice/orig-sum-two-integers)** · [Read and check yourself](https://sirizhao.github.io/code-trail/guides/en/debugging/) · [Download this image](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/debugging-en.png)

Before rewriting a whole program, keep the first error message and one input that brings it back. Change one thing and test with the same input.

## A compiler error appears before any output

Open [the first C exercise](https://sirizhao.github.io/code-trail/?lang=en#/practice/orig-hello-world). Save a copy of your solution first. Remove the semicolon at the end of the `printf` line on purpose and run the examples. A compiler translates code into instructions the computer can run. Here it reaches `return 0;` on the next line before it notices the unfinished statement.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/orig-hello-world"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/orig-hello-world-en.png" width="100%" alt="The compiler points to return after the previous line lost its semicolon"></a>

Put the `;` back and try again. Check for matching straight quotes and parentheses. Work on the next message after the first one disappears.

## The program runs but the answer is wrong

[Look at this attempt](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/c-mistake-en.png). Read the first failing case in order. **Input** is the given data, **Expected** is the target and **Actual** is what the program produced. Empty input is meaningful too. This greeting needs no numbers. It expects `·` where the exclamation point appeared too early. Change `C!` to `C·Path!` and try the same case.

## The examples pass but some tests fail

For [the sum problem](https://sirizhao.github.io/code-trail/?lang=en#/practice/orig-sum-two-integers), try positive numbers `3 5`, then a negative number in `-2 7`, then `0 0`. The answers should be 8, 5 and 0. Check each problem’s allowed range before you try zero, equal values or a limit.

[Two stops](https://sirizhao.github.io/code-trail/?lang=en#/practice/python-join) shows another mistake that a single good answer can hide.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/python-join"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/python-join-en.png" width="100%" alt="A fixed 13 happens to pass case one and fails the next case"></a>

## A useful question to ask a classmate

> I tried Two stops with 0 9. I expected 9 but got 13. I changed the line to add the two counts and got 9 on the next run.

Replace the title, input, prediction and result with yours. For a bug report, add your browser version and interface language. Remove names, IDs and private drafts.

---

[Next · One blank at a time](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/week.md) · [Quiz cards](https://github.com/SiriZhao/code-trail/blob/showcase/cards-en.md) · [Subject list](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md)
