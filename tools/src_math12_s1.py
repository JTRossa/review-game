"""Source for packs/math12-s1-review.js. Maths goes inside \\( ... \\) and is typeset by KaTeX.
   Run: python3 tools/src_math12_s1.py  (writes the pack and the .json upload copy)"""
import json, pathlib

T1, T2, T3, T4, T5, T6 = ("Limits and continuity", "Differentiation rules", "Curve analysis",
                          "Implicit, rates and optimization", "Riemann sums and trapezoids", "Integration")

def mc(topic, q, right, wrong, e):
    return {"topic": topic, "q": q, "o": [right] + wrong, "a": 0, "e": e}

def op(topic, q, model):
    return {"topic": topic, "type": "open", "q": q, "model": model}

Q = [
    # ---------- Limits and continuity ----------
    mc(T1, r"Find \(\displaystyle\lim_{x\to 4}\dfrac{x^2-16}{x-4}\).",
       r"\(8\)", [r"\(0\)", r"\(4\)", "The limit does not exist"],
       r"Substituting gives \(\frac{0}{0}\), so factor: \(\dfrac{(x-4)(x+4)}{x-4}=x+4\), which tends to \(8\)."),
    mc(T1, r"Find \(\displaystyle\lim_{x\to\infty}\dfrac{5x^2-3x}{2x^2+7}\).",
       r"\(\dfrac{5}{2}\)", [r"\(0\)", r"\(\infty\)", r"\(-\dfrac{3}{7}\)"],
       r"The highest powers are both \(x^2\), so the limit is the ratio of the leading coefficients, \(\frac{5}{2}\)."),
    mc(T1, r"Find \(\displaystyle\lim_{x\to 9}\dfrac{\sqrt{x}-3}{x-9}\).",
       r"\(\dfrac{1}{6}\)", [r"\(\dfrac{1}{3}\)", r"\(0\)", r"\(6\)"],
       r"\(x-9=(\sqrt{x}-3)(\sqrt{x}+3)\), so the expression becomes \(\dfrac{1}{\sqrt{x}+3}\), which tends to \(\frac{1}{6}\)."),
    mc(T1, r"\(f(x)=\begin{cases} kx+1, & x<2 \\ x^2-k, & x\ge 2 \end{cases}\) Find the value of \(k\) that makes \(f\) continuous at \(x=2\).",
       r"\(k=1\)", [r"\(k=3\)", r"\(k=\dfrac{5}{3}\)", r"\(k=-1\)"],
       r"The two pieces must meet at \(x=2\): \(2k+1=4-k\), so \(3k=3\) and \(k=1\)."),
    mc(T1, r"Find \(\displaystyle\lim_{x\to 0}\dfrac{\sin 3x}{x}\).",
       r"\(3\)", [r"\(1\)", r"\(0\)", r"\(\dfrac{1}{3}\)"],
       r"\(\dfrac{\sin 3x}{x}=3\cdot\dfrac{\sin 3x}{3x}\), and \(\dfrac{\sin\theta}{\theta}\to 1\), so the limit is \(3\)."),
    op(T1, r"Find \(\displaystyle\lim_{x\to 2}\dfrac{x^2+x-6}{x^2-4}\). Show your working.",
       r"Substituting gives \(\frac{0}{0}\), so \((x-2)\) is a factor of the top and the bottom." "\n"
       r"\(\dfrac{x^2+x-6}{x^2-4}=\dfrac{(x+3)(x-2)}{(x+2)(x-2)}=\dfrac{x+3}{x+2}\), for \(x\ne 2\)." "\n"
       r"Substitute \(x=2\): \(\dfrac{5}{4}\)." "\n"
       r"Watch for: \(\frac{0}{0}\) is never the final answer. Factor, cancel, then substitute again."),

    # ---------- Differentiation rules ----------
    mc(T2, r"Find \(\dfrac{\dd y}{\dd x}\) for \(y=x^3e^{2x}\).",
       r"\(x^2e^{2x}(3+2x)\)", [r"\(6x^2e^{2x}\)", r"\(3x^2e^{2x}\)", r"\(x^2e^{2x}(3+x)\)"],
       r"Product rule: \(3x^2e^{2x}+x^3\cdot 2e^{2x}=x^2e^{2x}(3+2x)\). The \(2\) comes from the chain rule on \(e^{2x}\)."),
    mc(T2, r"Find \(\dfrac{\dd y}{\dd x}\) for \(y=\ln(x^2+1)\).",
       r"\(\dfrac{2x}{x^2+1}\)", [r"\(\dfrac{1}{x^2+1}\)", r"\(2x\ln(x^2+1)\)", r"\(\dfrac{1}{2x}\)"],
       r"Chain rule: the derivative of the inside over the inside, \(\dfrac{2x}{x^2+1}\)."),
    mc(T2, r"Find \(\dfrac{\dd y}{\dd x}\) for \(y=\sin^2 x\).",
       r"\(2\sin x\cos x\)", [r"\(2\cos x\)", r"\(\cos^2 x\)", r"\(-2\sin x\cos x\)"],
       r"\(y=(\sin x)^2\), so the chain rule gives \(2\sin x\cdot\cos x\)."),
    mc(T2, r"\(y=\dfrac{x}{x+1}\). Find \(\dfrac{\dd y}{\dd x}\) when \(x=1\).",
       r"\(\dfrac{1}{4}\)", [r"\(\dfrac{1}{2}\)", r"\(-\dfrac{1}{4}\)", r"\(1\)"],
       r"Quotient rule: \(\dfrac{(x+1)(1)-x(1)}{(x+1)^2}=\dfrac{1}{(x+1)^2}\). At \(x=1\) this is \(\frac{1}{4}\)."),
    mc(T2, r"\(f(x)=(3x-1)^4\). Find \(f'(1)\).",
       r"\(96\)", [r"\(32\)", r"\(24\)", r"\(192\)"],
       r"\(f'(x)=4(3x-1)^3\cdot 3=12(3x-1)^3\). At \(x=1\): \(12\times 2^3=96\)."),
    op(T2, r"Use the quotient rule to find \(\dfrac{\dd y}{\dd x}\) for \(y=\dfrac{x^2}{2x+1}\). Simplify your answer.",
       r"\(u=x^2,\ v=2x+1\), so \(\dfrac{\dd u}{\dd x}=2x,\ \dfrac{\dd v}{\dd x}=2\)." "\n"
       r"\(\dfrac{\dd y}{\dd x}=\dfrac{(2x+1)(2x)-x^2(2)}{(2x+1)^2}=\dfrac{2x^2+2x}{(2x+1)^2}=\dfrac{2x(x+1)}{(2x+1)^2}\)" "\n"
       r"Watch for: the order matters, \(v\dfrac{\dd u}{\dd x}-u\dfrac{\dd v}{\dd x}\). Tidy the top only and leave the bottom factored."),

    # ---------- Curve analysis ----------
    mc(T3, r"Find the \(x\)-coordinates of the stationary points of \(y=x^3-12x\).",
       r"\(x=-2\) and \(x=2\)", [r"\(x=0\) and \(x=12\)", r"\(x=2\) only", r"\(x=0\) and \(x=2\sqrt{3}\)"],
       r"\(\dfrac{\dd y}{\dd x}=3x^2-12=0\), so \(x^2=4\) and \(x=\pm 2\)."),
    mc(T3, r"\(y=x^3-6x^2+5\). At which value of \(x\) is there a point of inflection?",
       r"\(x=2\)", [r"\(x=0\)", r"\(x=4\)", r"\(x=6\)"],
       r"\(\dfrac{\dd^2 y}{\dd x^2}=6x-12=0\) at \(x=2\), and it changes sign there (negative to positive)."),
    mc(T3, r"At a stationary point, \(f''(x)=0\). What can you conclude?",
       "The second derivative test fails, so use the first derivative test", ["It is a local maximum", "It is a local minimum", "It must be a point of inflection"],
       r"\(f''=0\) gives no information. For example, \(y=x^4\) has \(f''(0)=0\) but a minimum at \(x=0\). Check the sign of \(f'\) on either side."),
    mc(T3, r"Find the gradient of the normal to \(y=x^2+3x\) at \(x=1\).",
       r"\(-\dfrac{1}{5}\)", [r"\(5\)", r"\(\dfrac{1}{5}\)", r"\(-5\)"],
       r"The tangent gradient is \(2(1)+3=5\). The normal is perpendicular, so its gradient is \(-\frac{1}{5}\)."),
    mc(T3, r"Find the equation of the tangent to \(y=x^3\) at \(x=2\).",
       r"\(y=12x-16\)", [r"\(y=12x+8\)", r"\(y=3x+2\)", r"\(y=12x-8\)"],
       r"The point is \((2,8)\) and the gradient is \(3(2)^2=12\). \(y-8=12(x-2)\), so \(y=12x-16\)."),
    op(T3, r"\(f(x)=2x^3-3x^2-12x+4\). Find the coordinates of the stationary points and determine their nature. Justify your answers.",
       r"\(f'(x)=6x^2-6x-12=6(x-2)(x+1)=0\), so \(x=2\) or \(x=-1\)." "\n"
       r"\(f(2)=-16\) and \(f(-1)=11\), so the points are \((2,-16)\) and \((-1,11)\)." "\n"
       r"\(f''(x)=12x-6\). \(f''(2)=18>0\): local minimum at \((2,-16)\). \(f''(-1)=-18<0\): local maximum at \((-1,11)\)." "\n"
       r"Watch for: coordinates means both \(x\) and \(y\). Substitute into \(f\), not \(f'\)."),

    # ---------- Implicit, rates and optimization ----------
    mc(T4, r"\(x^2+y^2=25\). Find \(\dfrac{\dd y}{\dd x}\) at the point \((3,4)\).",
       r"\(-\dfrac{3}{4}\)", [r"\(\dfrac{3}{4}\)", r"\(-\dfrac{4}{3}\)", r"\(\dfrac{4}{3}\)"],
       r"\(2x+2y\dfrac{\dd y}{\dd x}=0\), so \(\dfrac{\dd y}{\dd x}=-\dfrac{x}{y}=-\dfrac{3}{4}\)."),
    mc(T4, r"\(xy=12\). Find \(\dfrac{\dd y}{\dd x}\) at the point \((2,6)\).",
       r"\(-3\)", [r"\(-\dfrac{1}{3}\)", r"\(3\)", r"\(6\)"],
       r"Product rule on \(xy\): \(y+x\dfrac{\dd y}{\dd x}=0\), so \(\dfrac{\dd y}{\dd x}=-\dfrac{y}{x}=-3\)."),
    mc(T4, r"The radius of a sphere increases at \(0.5\) cm/s. Find the rate at which the volume increases when \(r=4\) cm. \(\left(V=\frac{4}{3}\pi r^3\right)\)",
       r"\(32\pi\) cm³/s", [r"\(64\pi\) cm³/s", r"\(8\pi\) cm³/s", r"\(\dfrac{128\pi}{3}\) cm³/s"],
       r"\(\dfrac{\dd V}{\dd r}=4\pi r^2\). \(\dfrac{\dd V}{\dd t}=\dfrac{\dd V}{\dd r}\times\dfrac{\dd r}{\dd t}=4\pi(16)(0.5)=32\pi\) cm³/s."),
    mc(T4, r"The side of a square increases at \(3\) cm/s. Find the rate at which the area increases when the side is \(10\) cm.",
       r"\(60\) cm²/s", [r"\(20\) cm²/s", r"\(30\) cm²/s", r"\(100\) cm²/s"],
       r"\(A=x^2\), so \(\dfrac{\dd A}{\dd t}=2x\dfrac{\dd x}{\dd t}=2(10)(3)=60\) cm²/s."),
    mc(T4, "Two positive numbers add up to 20. What is the largest possible value of their product?",
       r"\(100\)", [r"\(96\)", r"\(75\)", r"\(400\)"],
       r"\(P=x(20-x)=20x-x^2\). \(P'(x)=20-2x=0\) at \(x=10\), and \(P''(x)=-2<0\), so the maximum is \(10\times 10=100\)."),
    op(T4, r"A curve has equation \(x^2+3xy+y^2=11\). Find the gradient of the curve at the point \((1,2)\).",
       r"Differentiate every term with respect to \(x\): \(2x+3y+3x\dfrac{\dd y}{\dd x}+2y\dfrac{\dd y}{\dd x}=0\)." "\n"
       r"Substitute \((1,2)\): \(2+6+3\dfrac{\dd y}{\dd x}+4\dfrac{\dd y}{\dd x}=0\), so \(7\dfrac{\dd y}{\dd x}=-8\)." "\n"
       r"\(\dfrac{\dd y}{\dd x}=-\dfrac{8}{7}\)" "\n"
       r"Watch for: \(3xy\) is a product, so it needs the product rule."),

    # ---------- Riemann sums and trapezoids ----------
    mc(T5, r"You estimate \(\displaystyle\int_1^7 f(x)\,\dd x\) using \(4\) strips of equal width. What is the strip width \(h\)?",
       r"\(1.5\)", [r"\(2\)", r"\(6\)", r"\(1.75\)"],
       r"\(h=\dfrac{b-a}{n}=\dfrac{7-1}{4}=1.5\)."),
    mc(T5, r"Estimate \(\displaystyle\int_0^2 x^2\,\dd x\) using a left Riemann sum with \(2\) strips.",
       r"\(1\)", [r"\(5\)", r"\(3\)", r"\(2\)"],
       r"\(h=1\). The left heights are \(f(0)=0\) and \(f(1)=1\), so the sum is \(1\times(0+1)=1\). (\(5\) is the right sum.)"),
    mc(T5, r"Estimate \(\displaystyle\int_0^2 x^2\,\dd x\) using the trapezoidal rule with \(2\) strips.",
       r"\(3\)", [r"\(\dfrac{8}{3}\)", r"\(2.5\)", r"\(6\)"],
       r"\(\dfrac{h}{2}\left[f(0)+2f(1)+f(2)\right]=\dfrac{1}{2}(0+2+4)=3\). The exact value is \(\frac{8}{3}\), so this is an overestimate."),
    mc(T5, r"\(f\) is increasing on \([a,b]\). A left Riemann sum for \(\displaystyle\int_a^b f(x)\,\dd x\) will be:",
       "An underestimate", ["An overestimate", "Exact", "Impossible to tell"],
       "For an increasing function, the left edge of each strip is the lowest point, so every rectangle sits under the curve."),
    mc(T5, r"\(f\) is concave up on \([a,b]\). The trapezoidal rule for \(\displaystyle\int_a^b f(x)\,\dd x\) will be:",
       "An overestimate", ["An underestimate", "Exact", "Impossible to tell"],
       "When the curve is concave up, the straight top edge of each trapezium lies above the curve."),
    op(T5, r"\(f\) is decreasing and concave up on \([a,b]\). State whether a left Riemann sum and the trapezoidal rule give an overestimate or an underestimate of \(\displaystyle\int_a^b f(x)\,\dd x\). Give a reason for each.",
       "Left Riemann sum: an overestimate. The function is decreasing, so the left edge of each strip is the highest point and every rectangle sits above the curve.\n"
       "Trapezoidal rule: an overestimate. The function is concave up, so the straight top edge of each trapezium lies above the curve.\n"
       "Watch for: increasing or decreasing decides Riemann sums; concave up or down decides the trapezoidal rule."),

    # ---------- Integration ----------
    mc(T6, r"Find \(\displaystyle\int (6x^2-4x+3)\,\dd x\).",
       r"\(2x^3-2x^2+3x+C\)", [r"\(12x-4+C\)", r"\(2x^3-4x^2+3x+C\)", r"\(6x^3-4x^2+3x+C\)"],
       r"Add one to each power and divide by the new power: \(\dfrac{6x^3}{3}-\dfrac{4x^2}{2}+3x+C\)."),
    mc(T6, r"Evaluate \(\displaystyle\int_1^3 (2x+1)\,\dd x\).",
       r"\(10\)", [r"\(12\)", r"\(8\)", r"\(14\)"],
       r"\(\left[x^2+x\right]_1^3=(9+3)-(1+1)=12-2=10\)."),
    mc(T6, r"Find \(\displaystyle\int e^{3x}\,\dd x\).",
       r"\(\dfrac{1}{3}e^{3x}+C\)", [r"\(3e^{3x}+C\)", r"\(e^{3x}+C\)", r"\(\dfrac{1}{4}e^{4x}+C\)"],
       r"Differentiating \(e^{3x}\) gives \(3e^{3x}\), so divide by \(3\) when you integrate."),
    mc(T6, r"Use the substitution \(u=x^2+1\) to find \(\displaystyle\int 2x(x^2+1)^5\,\dd x\).",
       r"\(\dfrac{(x^2+1)^6}{6}+C\)", [r"\((x^2+1)^6+C\)", r"\(\dfrac{(x^2+1)^6}{3}+C\)", r"\(\dfrac{x^2(x^2+1)^6}{6}+C\)"],
       r"\(\dfrac{\dd u}{\dd x}=2x\), so \(2x\,\dd x=\dd u\) and the integral becomes \(\displaystyle\int u^5\,\dd u=\dfrac{u^6}{6}+C\)."),
    mc(T6, r"Use integration by parts to find \(\displaystyle\int x\cos x\,\dd x\).",
       r"\(x\sin x+\cos x+C\)", [r"\(x\sin x-\cos x+C\)", r"\(-x\sin x+\cos x+C\)", r"\(\dfrac{x^2}{2}\sin x+C\)"],
       r"\(u=x,\ \dfrac{\dd v}{\dd x}=\cos x\), so \(\dfrac{\dd u}{\dd x}=1,\ v=\sin x\). \(x\sin x-\displaystyle\int\sin x\,\dd x=x\sin x+\cos x+C\)."),
    op(T6, r"Use integration by parts to find the exact value of \(\displaystyle\int_0^{\pi} x\sin x\,\dd x\).",
       r"LATE: \(u=x,\ \dfrac{\dd v}{\dd x}=\sin x\), so \(\dfrac{\dd u}{\dd x}=1,\ v=-\cos x\)." "\n"
       r"\(\displaystyle\int x\sin x\,\dd x=-x\cos x+\int\cos x\,\dd x=-x\cos x+\sin x\)" "\n"
       r"\(\left[-x\cos x+\sin x\right]_0^{\pi}=(-\pi\cos\pi+\sin\pi)-(0+0)=\pi\)" "\n"
       r"Watch for: \(v=-\cos x\), so take care with the minus signs."),
]

pack = {"id": "math12a-s1", "subject": "Maths (Grade 12)", "title": "Grade 12 Accelerated Maths: Semester 1 Review",
        "subtitle": "Units 1 and 2 · Differentiation and Integration", "questions": Q}
root = pathlib.Path(__file__).resolve().parent.parent
body = json.dumps(pack, ensure_ascii=False, indent=2)
(root / "packs/math12-s1-review.js").write_text(
    "/* Box Blast question pack: Grade 12 Accelerated Maths, Semester 1 review (Units 1 and 2).\n"
    "   Notation follows the Grade 12A lesson decks. Maths inside \\( ... \\) is typeset by KaTeX.\n"
    "   Edit tools/src_math12_s1.py, not this file. No items copied from the semester exam. */\n"
    "window.BOX_BLAST_PACKS = window.BOX_BLAST_PACKS || [];\nwindow.BOX_BLAST_PACKS.push(" + body + ");\n", encoding="utf-8")
(root / "dist/MATH_G12A_S1_BoxBlast_Pack.json").write_text(body, encoding="utf-8")
print(len(Q), "questions,", sum(q.get("type") == "open" for q in Q), "open")
