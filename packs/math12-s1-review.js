/* Box Blast question pack: Grade 12 Accelerated Maths, Semester 1 review (Units 1 and 2).
   Notation follows the Grade 12A lesson decks. Maths inside \( ... \) is typeset by KaTeX.
   Edit tools/src_math12_s1.py, not this file. No items copied from the semester exam. */
window.BOX_BLAST_PACKS = window.BOX_BLAST_PACKS || [];
window.BOX_BLAST_PACKS.push({
  "id": "math12a-s1",
  "subject": "Maths (Grade 12)",
  "title": "Grade 12 Accelerated Maths: Semester 1 Review",
  "subtitle": "Units 1 and 2 · Differentiation and Integration",
  "questions": [
    {
      "topic": "Limits and continuity",
      "q": "Find \\(\\displaystyle\\lim_{x\\to 4}\\dfrac{x^2-16}{x-4}\\).",
      "o": [
        "\\(8\\)",
        "\\(0\\)",
        "\\(4\\)",
        "The limit does not exist"
      ],
      "a": 0,
      "e": "Substituting gives \\(\\frac{0}{0}\\), so factor: \\(\\dfrac{(x-4)(x+4)}{x-4}=x+4\\), which tends to \\(8\\)."
    },
    {
      "topic": "Limits and continuity",
      "q": "Find \\(\\displaystyle\\lim_{x\\to\\infty}\\dfrac{5x^2-3x}{2x^2+7}\\).",
      "o": [
        "\\(\\dfrac{5}{2}\\)",
        "\\(0\\)",
        "\\(\\infty\\)",
        "\\(-\\dfrac{3}{7}\\)"
      ],
      "a": 0,
      "e": "The highest powers are both \\(x^2\\), so the limit is the ratio of the leading coefficients, \\(\\frac{5}{2}\\)."
    },
    {
      "topic": "Limits and continuity",
      "q": "Find \\(\\displaystyle\\lim_{x\\to 9}\\dfrac{\\sqrt{x}-3}{x-9}\\).",
      "o": [
        "\\(\\dfrac{1}{6}\\)",
        "\\(\\dfrac{1}{3}\\)",
        "\\(0\\)",
        "\\(6\\)"
      ],
      "a": 0,
      "e": "\\(x-9=(\\sqrt{x}-3)(\\sqrt{x}+3)\\), so the expression becomes \\(\\dfrac{1}{\\sqrt{x}+3}\\), which tends to \\(\\frac{1}{6}\\)."
    },
    {
      "topic": "Limits and continuity",
      "q": "\\(f(x)=\\begin{cases} kx+1, & x<2 \\\\ x^2-k, & x\\ge 2 \\end{cases}\\) Find the value of \\(k\\) that makes \\(f\\) continuous at \\(x=2\\).",
      "o": [
        "\\(k=1\\)",
        "\\(k=3\\)",
        "\\(k=\\dfrac{5}{3}\\)",
        "\\(k=-1\\)"
      ],
      "a": 0,
      "e": "The two pieces must meet at \\(x=2\\): \\(2k+1=4-k\\), so \\(3k=3\\) and \\(k=1\\)."
    },
    {
      "topic": "Limits and continuity",
      "q": "Find \\(\\displaystyle\\lim_{x\\to 0}\\dfrac{\\sin 3x}{x}\\).",
      "o": [
        "\\(3\\)",
        "\\(1\\)",
        "\\(0\\)",
        "\\(\\dfrac{1}{3}\\)"
      ],
      "a": 0,
      "e": "\\(\\dfrac{\\sin 3x}{x}=3\\cdot\\dfrac{\\sin 3x}{3x}\\), and \\(\\dfrac{\\sin\\theta}{\\theta}\\to 1\\), so the limit is \\(3\\)."
    },
    {
      "topic": "Limits and continuity",
      "type": "open",
      "q": "Find \\(\\displaystyle\\lim_{x\\to 2}\\dfrac{x^2+x-6}{x^2-4}\\). Show your working.",
      "model": "Substituting gives \\(\\frac{0}{0}\\), so \\((x-2)\\) is a factor of the top and the bottom.\n\\(\\dfrac{x^2+x-6}{x^2-4}=\\dfrac{(x+3)(x-2)}{(x+2)(x-2)}=\\dfrac{x+3}{x+2}\\), for \\(x\\ne 2\\).\nSubstitute \\(x=2\\): \\(\\dfrac{5}{4}\\).\nWatch for: \\(\\frac{0}{0}\\) is never the final answer. Factor, cancel, then substitute again."
    },
    {
      "topic": "Differentiation rules",
      "q": "Find \\(\\dfrac{\\dd y}{\\dd x}\\) for \\(y=x^3e^{2x}\\).",
      "o": [
        "\\(x^2e^{2x}(3+2x)\\)",
        "\\(6x^2e^{2x}\\)",
        "\\(3x^2e^{2x}\\)",
        "\\(x^2e^{2x}(3+x)\\)"
      ],
      "a": 0,
      "e": "Product rule: \\(3x^2e^{2x}+x^3\\cdot 2e^{2x}=x^2e^{2x}(3+2x)\\). The \\(2\\) comes from the chain rule on \\(e^{2x}\\)."
    },
    {
      "topic": "Differentiation rules",
      "q": "Find \\(\\dfrac{\\dd y}{\\dd x}\\) for \\(y=\\ln(x^2+1)\\).",
      "o": [
        "\\(\\dfrac{2x}{x^2+1}\\)",
        "\\(\\dfrac{1}{x^2+1}\\)",
        "\\(2x\\ln(x^2+1)\\)",
        "\\(\\dfrac{1}{2x}\\)"
      ],
      "a": 0,
      "e": "Chain rule: the derivative of the inside over the inside, \\(\\dfrac{2x}{x^2+1}\\)."
    },
    {
      "topic": "Differentiation rules",
      "q": "Find \\(\\dfrac{\\dd y}{\\dd x}\\) for \\(y=\\sin^2 x\\).",
      "o": [
        "\\(2\\sin x\\cos x\\)",
        "\\(2\\cos x\\)",
        "\\(\\cos^2 x\\)",
        "\\(-2\\sin x\\cos x\\)"
      ],
      "a": 0,
      "e": "\\(y=(\\sin x)^2\\), so the chain rule gives \\(2\\sin x\\cdot\\cos x\\)."
    },
    {
      "topic": "Differentiation rules",
      "q": "\\(y=\\dfrac{x}{x+1}\\). Find \\(\\dfrac{\\dd y}{\\dd x}\\) when \\(x=1\\).",
      "o": [
        "\\(\\dfrac{1}{4}\\)",
        "\\(\\dfrac{1}{2}\\)",
        "\\(-\\dfrac{1}{4}\\)",
        "\\(1\\)"
      ],
      "a": 0,
      "e": "Quotient rule: \\(\\dfrac{(x+1)(1)-x(1)}{(x+1)^2}=\\dfrac{1}{(x+1)^2}\\). At \\(x=1\\) this is \\(\\frac{1}{4}\\)."
    },
    {
      "topic": "Differentiation rules",
      "q": "\\(f(x)=(3x-1)^4\\). Find \\(f'(1)\\).",
      "o": [
        "\\(96\\)",
        "\\(32\\)",
        "\\(24\\)",
        "\\(192\\)"
      ],
      "a": 0,
      "e": "\\(f'(x)=4(3x-1)^3\\cdot 3=12(3x-1)^3\\). At \\(x=1\\): \\(12\\times 2^3=96\\)."
    },
    {
      "topic": "Differentiation rules",
      "type": "open",
      "q": "Use the quotient rule to find \\(\\dfrac{\\dd y}{\\dd x}\\) for \\(y=\\dfrac{x^2}{2x+1}\\). Simplify your answer.",
      "model": "\\(u=x^2,\\ v=2x+1\\), so \\(\\dfrac{\\dd u}{\\dd x}=2x,\\ \\dfrac{\\dd v}{\\dd x}=2\\).\n\\(\\dfrac{\\dd y}{\\dd x}=\\dfrac{(2x+1)(2x)-x^2(2)}{(2x+1)^2}=\\dfrac{2x^2+2x}{(2x+1)^2}=\\dfrac{2x(x+1)}{(2x+1)^2}\\)\nWatch for: the order matters, \\(v\\dfrac{\\dd u}{\\dd x}-u\\dfrac{\\dd v}{\\dd x}\\). Tidy the top only and leave the bottom factored."
    },
    {
      "topic": "Curve analysis",
      "q": "Find the \\(x\\)-coordinates of the stationary points of \\(y=x^3-12x\\).",
      "o": [
        "\\(x=-2\\) and \\(x=2\\)",
        "\\(x=0\\) and \\(x=12\\)",
        "\\(x=2\\) only",
        "\\(x=0\\) and \\(x=2\\sqrt{3}\\)"
      ],
      "a": 0,
      "e": "\\(\\dfrac{\\dd y}{\\dd x}=3x^2-12=0\\), so \\(x^2=4\\) and \\(x=\\pm 2\\)."
    },
    {
      "topic": "Curve analysis",
      "q": "\\(y=x^3-6x^2+5\\). At which value of \\(x\\) is there a point of inflection?",
      "o": [
        "\\(x=2\\)",
        "\\(x=0\\)",
        "\\(x=4\\)",
        "\\(x=6\\)"
      ],
      "a": 0,
      "e": "\\(\\dfrac{\\dd^2 y}{\\dd x^2}=6x-12=0\\) at \\(x=2\\), and it changes sign there (negative to positive)."
    },
    {
      "topic": "Curve analysis",
      "q": "At a stationary point, \\(f''(x)=0\\). What can you conclude?",
      "o": [
        "The second derivative test fails, so use the first derivative test",
        "It is a local maximum",
        "It is a local minimum",
        "It must be a point of inflection"
      ],
      "a": 0,
      "e": "\\(f''=0\\) gives no information. For example, \\(y=x^4\\) has \\(f''(0)=0\\) but a minimum at \\(x=0\\). Check the sign of \\(f'\\) on either side."
    },
    {
      "topic": "Curve analysis",
      "q": "Find the gradient of the normal to \\(y=x^2+3x\\) at \\(x=1\\).",
      "o": [
        "\\(-\\dfrac{1}{5}\\)",
        "\\(5\\)",
        "\\(\\dfrac{1}{5}\\)",
        "\\(-5\\)"
      ],
      "a": 0,
      "e": "The tangent gradient is \\(2(1)+3=5\\). The normal is perpendicular, so its gradient is \\(-\\frac{1}{5}\\)."
    },
    {
      "topic": "Curve analysis",
      "q": "Find the equation of the tangent to \\(y=x^3\\) at \\(x=2\\).",
      "o": [
        "\\(y=12x-16\\)",
        "\\(y=12x+8\\)",
        "\\(y=3x+2\\)",
        "\\(y=12x-8\\)"
      ],
      "a": 0,
      "e": "The point is \\((2,8)\\) and the gradient is \\(3(2)^2=12\\). \\(y-8=12(x-2)\\), so \\(y=12x-16\\)."
    },
    {
      "topic": "Curve analysis",
      "type": "open",
      "q": "\\(f(x)=2x^3-3x^2-12x+4\\). Find the coordinates of the stationary points and determine their nature. Justify your answers.",
      "model": "\\(f'(x)=6x^2-6x-12=6(x-2)(x+1)=0\\), so \\(x=2\\) or \\(x=-1\\).\n\\(f(2)=-16\\) and \\(f(-1)=11\\), so the points are \\((2,-16)\\) and \\((-1,11)\\).\n\\(f''(x)=12x-6\\). \\(f''(2)=18>0\\): local minimum at \\((2,-16)\\). \\(f''(-1)=-18<0\\): local maximum at \\((-1,11)\\).\nWatch for: coordinates means both \\(x\\) and \\(y\\). Substitute into \\(f\\), not \\(f'\\)."
    },
    {
      "topic": "Implicit, rates and optimization",
      "q": "\\(x^2+y^2=25\\). Find \\(\\dfrac{\\dd y}{\\dd x}\\) at the point \\((3,4)\\).",
      "o": [
        "\\(-\\dfrac{3}{4}\\)",
        "\\(\\dfrac{3}{4}\\)",
        "\\(-\\dfrac{4}{3}\\)",
        "\\(\\dfrac{4}{3}\\)"
      ],
      "a": 0,
      "e": "\\(2x+2y\\dfrac{\\dd y}{\\dd x}=0\\), so \\(\\dfrac{\\dd y}{\\dd x}=-\\dfrac{x}{y}=-\\dfrac{3}{4}\\)."
    },
    {
      "topic": "Implicit, rates and optimization",
      "q": "\\(xy=12\\). Find \\(\\dfrac{\\dd y}{\\dd x}\\) at the point \\((2,6)\\).",
      "o": [
        "\\(-3\\)",
        "\\(-\\dfrac{1}{3}\\)",
        "\\(3\\)",
        "\\(6\\)"
      ],
      "a": 0,
      "e": "Product rule on \\(xy\\): \\(y+x\\dfrac{\\dd y}{\\dd x}=0\\), so \\(\\dfrac{\\dd y}{\\dd x}=-\\dfrac{y}{x}=-3\\)."
    },
    {
      "topic": "Implicit, rates and optimization",
      "q": "The radius of a sphere increases at \\(0.5\\) cm/s. Find the rate at which the volume increases when \\(r=4\\) cm. \\(\\left(V=\\frac{4}{3}\\pi r^3\\right)\\)",
      "o": [
        "\\(32\\pi\\) cm³/s",
        "\\(64\\pi\\) cm³/s",
        "\\(8\\pi\\) cm³/s",
        "\\(\\dfrac{128\\pi}{3}\\) cm³/s"
      ],
      "a": 0,
      "e": "\\(\\dfrac{\\dd V}{\\dd r}=4\\pi r^2\\). \\(\\dfrac{\\dd V}{\\dd t}=\\dfrac{\\dd V}{\\dd r}\\times\\dfrac{\\dd r}{\\dd t}=4\\pi(16)(0.5)=32\\pi\\) cm³/s."
    },
    {
      "topic": "Implicit, rates and optimization",
      "q": "The side of a square increases at \\(3\\) cm/s. Find the rate at which the area increases when the side is \\(10\\) cm.",
      "o": [
        "\\(60\\) cm²/s",
        "\\(20\\) cm²/s",
        "\\(30\\) cm²/s",
        "\\(100\\) cm²/s"
      ],
      "a": 0,
      "e": "\\(A=x^2\\), so \\(\\dfrac{\\dd A}{\\dd t}=2x\\dfrac{\\dd x}{\\dd t}=2(10)(3)=60\\) cm²/s."
    },
    {
      "topic": "Implicit, rates and optimization",
      "q": "Two positive numbers add up to 20. What is the largest possible value of their product?",
      "o": [
        "\\(100\\)",
        "\\(96\\)",
        "\\(75\\)",
        "\\(400\\)"
      ],
      "a": 0,
      "e": "\\(P=x(20-x)=20x-x^2\\). \\(P'(x)=20-2x=0\\) at \\(x=10\\), and \\(P''(x)=-2<0\\), so the maximum is \\(10\\times 10=100\\)."
    },
    {
      "topic": "Implicit, rates and optimization",
      "type": "open",
      "q": "A curve has equation \\(x^2+3xy+y^2=11\\). Find the gradient of the curve at the point \\((1,2)\\).",
      "model": "Differentiate every term with respect to \\(x\\): \\(2x+3y+3x\\dfrac{\\dd y}{\\dd x}+2y\\dfrac{\\dd y}{\\dd x}=0\\).\nSubstitute \\((1,2)\\): \\(2+6+3\\dfrac{\\dd y}{\\dd x}+4\\dfrac{\\dd y}{\\dd x}=0\\), so \\(7\\dfrac{\\dd y}{\\dd x}=-8\\).\n\\(\\dfrac{\\dd y}{\\dd x}=-\\dfrac{8}{7}\\)\nWatch for: \\(3xy\\) is a product, so it needs the product rule."
    },
    {
      "topic": "Riemann sums and trapezoids",
      "q": "You estimate \\(\\displaystyle\\int_1^7 f(x)\\,\\dd x\\) using \\(4\\) strips of equal width. What is the strip width \\(h\\)?",
      "o": [
        "\\(1.5\\)",
        "\\(2\\)",
        "\\(6\\)",
        "\\(1.75\\)"
      ],
      "a": 0,
      "e": "\\(h=\\dfrac{b-a}{n}=\\dfrac{7-1}{4}=1.5\\)."
    },
    {
      "topic": "Riemann sums and trapezoids",
      "q": "Estimate \\(\\displaystyle\\int_0^2 x^2\\,\\dd x\\) using a left Riemann sum with \\(2\\) strips.",
      "o": [
        "\\(1\\)",
        "\\(5\\)",
        "\\(3\\)",
        "\\(2\\)"
      ],
      "a": 0,
      "e": "\\(h=1\\). The left heights are \\(f(0)=0\\) and \\(f(1)=1\\), so the sum is \\(1\\times(0+1)=1\\). (\\(5\\) is the right sum.)"
    },
    {
      "topic": "Riemann sums and trapezoids",
      "q": "Estimate \\(\\displaystyle\\int_0^2 x^2\\,\\dd x\\) using the trapezoidal rule with \\(2\\) strips.",
      "o": [
        "\\(3\\)",
        "\\(\\dfrac{8}{3}\\)",
        "\\(2.5\\)",
        "\\(6\\)"
      ],
      "a": 0,
      "e": "\\(\\dfrac{h}{2}\\left[f(0)+2f(1)+f(2)\\right]=\\dfrac{1}{2}(0+2+4)=3\\). The exact value is \\(\\frac{8}{3}\\), so this is an overestimate."
    },
    {
      "topic": "Riemann sums and trapezoids",
      "q": "\\(f\\) is increasing on \\([a,b]\\). A left Riemann sum for \\(\\displaystyle\\int_a^b f(x)\\,\\dd x\\) will be:",
      "o": [
        "An underestimate",
        "An overestimate",
        "Exact",
        "Impossible to tell"
      ],
      "a": 0,
      "e": "For an increasing function, the left edge of each strip is the lowest point, so every rectangle sits under the curve."
    },
    {
      "topic": "Riemann sums and trapezoids",
      "q": "\\(f\\) is concave up on \\([a,b]\\). The trapezoidal rule for \\(\\displaystyle\\int_a^b f(x)\\,\\dd x\\) will be:",
      "o": [
        "An overestimate",
        "An underestimate",
        "Exact",
        "Impossible to tell"
      ],
      "a": 0,
      "e": "When the curve is concave up, the straight top edge of each trapezium lies above the curve."
    },
    {
      "topic": "Riemann sums and trapezoids",
      "type": "open",
      "q": "\\(f\\) is decreasing and concave up on \\([a,b]\\). State whether a left Riemann sum and the trapezoidal rule give an overestimate or an underestimate of \\(\\displaystyle\\int_a^b f(x)\\,\\dd x\\). Give a reason for each.",
      "model": "Left Riemann sum: an overestimate. The function is decreasing, so the left edge of each strip is the highest point and every rectangle sits above the curve.\nTrapezoidal rule: an overestimate. The function is concave up, so the straight top edge of each trapezium lies above the curve.\nWatch for: increasing or decreasing decides Riemann sums; concave up or down decides the trapezoidal rule."
    },
    {
      "topic": "Integration",
      "q": "Find \\(\\displaystyle\\int (6x^2-4x+3)\\,\\dd x\\).",
      "o": [
        "\\(2x^3-2x^2+3x+C\\)",
        "\\(12x-4+C\\)",
        "\\(2x^3-4x^2+3x+C\\)",
        "\\(6x^3-4x^2+3x+C\\)"
      ],
      "a": 0,
      "e": "Add one to each power and divide by the new power: \\(\\dfrac{6x^3}{3}-\\dfrac{4x^2}{2}+3x+C\\)."
    },
    {
      "topic": "Integration",
      "q": "Evaluate \\(\\displaystyle\\int_1^3 (2x+1)\\,\\dd x\\).",
      "o": [
        "\\(10\\)",
        "\\(12\\)",
        "\\(8\\)",
        "\\(14\\)"
      ],
      "a": 0,
      "e": "\\(\\left[x^2+x\\right]_1^3=(9+3)-(1+1)=12-2=10\\)."
    },
    {
      "topic": "Integration",
      "q": "Find \\(\\displaystyle\\int e^{3x}\\,\\dd x\\).",
      "o": [
        "\\(\\dfrac{1}{3}e^{3x}+C\\)",
        "\\(3e^{3x}+C\\)",
        "\\(e^{3x}+C\\)",
        "\\(\\dfrac{1}{4}e^{4x}+C\\)"
      ],
      "a": 0,
      "e": "Differentiating \\(e^{3x}\\) gives \\(3e^{3x}\\), so divide by \\(3\\) when you integrate."
    },
    {
      "topic": "Integration",
      "q": "Use the substitution \\(u=x^2+1\\) to find \\(\\displaystyle\\int 2x(x^2+1)^5\\,\\dd x\\).",
      "o": [
        "\\(\\dfrac{(x^2+1)^6}{6}+C\\)",
        "\\((x^2+1)^6+C\\)",
        "\\(\\dfrac{(x^2+1)^6}{3}+C\\)",
        "\\(\\dfrac{x^2(x^2+1)^6}{6}+C\\)"
      ],
      "a": 0,
      "e": "\\(\\dfrac{\\dd u}{\\dd x}=2x\\), so \\(2x\\,\\dd x=\\dd u\\) and the integral becomes \\(\\displaystyle\\int u^5\\,\\dd u=\\dfrac{u^6}{6}+C\\)."
    },
    {
      "topic": "Integration",
      "q": "Use integration by parts to find \\(\\displaystyle\\int x\\cos x\\,\\dd x\\).",
      "o": [
        "\\(x\\sin x+\\cos x+C\\)",
        "\\(x\\sin x-\\cos x+C\\)",
        "\\(-x\\sin x+\\cos x+C\\)",
        "\\(\\dfrac{x^2}{2}\\sin x+C\\)"
      ],
      "a": 0,
      "e": "\\(u=x,\\ \\dfrac{\\dd v}{\\dd x}=\\cos x\\), so \\(\\dfrac{\\dd u}{\\dd x}=1,\\ v=\\sin x\\). \\(x\\sin x-\\displaystyle\\int\\sin x\\,\\dd x=x\\sin x+\\cos x+C\\)."
    },
    {
      "topic": "Integration",
      "type": "open",
      "q": "Use integration by parts to find the exact value of \\(\\displaystyle\\int_0^{\\pi} x\\sin x\\,\\dd x\\).",
      "model": "LATE: \\(u=x,\\ \\dfrac{\\dd v}{\\dd x}=\\sin x\\), so \\(\\dfrac{\\dd u}{\\dd x}=1,\\ v=-\\cos x\\).\n\\(\\displaystyle\\int x\\sin x\\,\\dd x=-x\\cos x+\\int\\cos x\\,\\dd x=-x\\cos x+\\sin x\\)\n\\(\\left[-x\\cos x+\\sin x\\right]_0^{\\pi}=(-\\pi\\cos\\pi+\\sin\\pi)-(0+0)=\\pi\\)\nWatch for: \\(v=-\\cos x\\), so take care with the minus signs."
    }
  ]
});
