# The logistic map at parameter three

[Read the six-page note](note.pdf) · [LaTeX source](note.tex) · [Exact checks](verify.py) · [Numerical experiment](asymptotic.py)

How can you write the state after $n$ steps of $f(x)=3x(1-x)$ without first calculating the preceding states?

For $n\ge 1$, set $t=x$ if $\Re x\le 1/2$ and $t=1-x$ otherwise. Then

$$
f^{\circ n}(x) = \psi\left(3^n H\left(\frac{t}{3/2-t}\right)\right).
$$

The two functions are fixed. Equations (2) and (3) give their coefficients by finite sums over trees and coefficient extraction. The substitution sends every complex input into the convergence disk of $H$. On the real interval $[0,1]$ its argument lies in $[0,1/2]$. The outer series is entire.

For instance, starting at $1/2$ gives $3/4$, then $9/16$, then $189/256$. Equation (5) is a second, finite formula for the full polynomial of degree $2^n$. The formulas establish exact identities. Evaluating them for large $n$ can be expensive and numerically unstable.

## Convergence and branching processes

Pages 4–6 treat $f_s(x)=sx(1-x)$. They give a proof of the Taylor radius proposed in [Curtright and Zachos, equation (22)](https://arxiv.org/pdf/1002.0104#page=5) for the nondegenerate positive parameters, and derive a near-critical expansion for the inverse radius $B_s$ as $s$ increases to one. With $\delta=1-s$ and $L=\log(1/\delta)$,

$$
B_s^{-1}=\delta^{-1}+L+C_{*}-1+\tfrac12\delta L^2+O(\delta L).
$$

The constant comes from the orbit of $1/2$ at $s=1$. In a binary branching process with two children with probability $s/2$ and zero otherwise, the probability of surviving to generation $n$ is asymptotic to $2 B_s s^n$ for fixed $0<s<1$.

## Reproduce the checks

Use Python 3.10 or newer. Both scripts use the standard library.

```sh
python verify.py
python asymptotic.py
```

The first script compares every polynomial coefficient through $n=6$ and checks the inverse series through degree 24 using rational arithmetic. The second estimates the limiting constant and tests the scaling in equation (7) using floating-point arithmetic. The proofs are in the note. To rebuild the PDF, run `tectonic note.tex`.

## Scope and prior work

This AI-generated research note is a proposed answer to the [MathPuzzle question](https://mathpuzzle.com/prizes.html), which asks for an exact formula. It uses convergent series and finite algebraic expressions. An elementary closed form remains outside its scope. The public listing and [2001 announcement](https://mathpuzzle.com/Aug52001.htm) do not establish current eligibility, acceptance, or payment.

The analytic linearization method is classical. Earlier work includes [Rabinovich and coauthors](https://people.tamu.edu/~gberkolaiko/papers/pdf/paRBBSH95.pdf), [Curtright and Veitia](https://arxiv.org/abs/1005.5030), and [Marmi’s account of the Yoccoz function](https://arxiv.org/abs/math/0009232). This note has not undergone independent peer review. No priority claim is made.
