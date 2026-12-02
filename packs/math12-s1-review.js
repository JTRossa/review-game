/* Box Blast question pack: Grade 12 Accelerated Maths, Semester 1 review (Units 1 and 2).
   Built from the Grade 12A Semester 1 Review Pack topics. No items copied from the semester exam. */
window.BOX_BLAST_PACKS = window.BOX_BLAST_PACKS || [];
window.BOX_BLAST_PACKS.push({
  "id": "math12a-s1",
  "subject": "Maths (Grade 12)",
  "title": "Grade 12 Accelerated Maths: Semester 1 Review",
  "subtitle": "Units 1 and 2 · Differentiation and Integration",
  "questions": [
    {
      "topic": "Limits and continuity",
      "q": "Find lim (x → 4) of (x² − 16)/(x − 4).",
      "o": [
        "8",
        "0",
        "4",
        "Does not exist"
      ],
      "a": 0,
      "e": "Substituting gives 0/0, so factor: (x − 4)(x + 4)/(x − 4) = x + 4, which tends to 8."
    },
    {
      "topic": "Limits and continuity",
      "q": "Find lim (x → ∞) of (5x² − 3x)/(2x² + 7).",
      "o": [
        "5/2",
        "0",
        "∞",
        "−3/7"
      ],
      "a": 0,
      "e": "The highest powers match, so the limit is the ratio of the leading coefficients: 5/2."
    },
    {
      "topic": "Limits and continuity",
      "q": "Find lim (x → 9) of (√x − 3)/(x − 9).",
      "o": [
        "1/6",
        "1/3",
        "0",
        "6"
      ],
      "a": 0,
      "e": "x − 9 = (√x − 3)(√x + 3), so the expression becomes 1/(√x + 3), which tends to 1/6."
    },
    {
      "topic": "Limits and continuity",
      "q": "f(x) = kx + 1 for x < 2, and f(x) = x² − k for x ≥ 2. Which value of k makes f continuous at x = 2?",
      "o": [
        "k = 1",
        "k = 3",
        "k = 5/3",
        "k = −1"
      ],
      "a": 0,
      "e": "The pieces must meet: 2k + 1 = 4 − k, so 3k = 3 and k = 1."
    },
    {
      "topic": "Limits and continuity",
      "q": "Find lim (x → 0) of sin(3x)/x.",
      "o": [
        "3",
        "1",
        "0",
        "1/3"
      ],
      "a": 0,
      "e": "sin(3x)/x = 3 · sin(3x)/(3x), and sin(θ)/θ tends to 1, so the limit is 3."
    },
    {
      "topic": "Differentiation rules",
      "q": "Differentiate y = x³e²ˣ.",
      "o": [
        "x²e²ˣ(3 + 2x)",
        "6x²e²ˣ",
        "3x²e²ˣ",
        "x²e²ˣ(3 + x)"
      ],
      "a": 0,
      "e": "Product rule: 3x²e²ˣ + x³ · 2e²ˣ = x²e²ˣ(3 + 2x)."
    },
    {
      "topic": "Differentiation rules",
      "q": "Differentiate y = ln(x² + 1).",
      "o": [
        "2x/(x² + 1)",
        "1/(x² + 1)",
        "2x · ln(x² + 1)",
        "1/(2x)"
      ],
      "a": 0,
      "e": "Chain rule: derivative of the inside over the inside, 2x/(x² + 1)."
    },
    {
      "topic": "Differentiation rules",
      "q": "Differentiate y = sin²x.",
      "o": [
        "2 sin x cos x",
        "2 cos x",
        "cos²x",
        "−2 sin x cos x"
      ],
      "a": 0,
      "e": "y = (sin x)², so the chain rule gives 2 sin x · cos x."
    },
    {
      "topic": "Differentiation rules",
      "q": "y = x/(x + 1). Find dy/dx when x = 1.",
      "o": [
        "1/4",
        "1/2",
        "−1/4",
        "1"
      ],
      "a": 0,
      "e": "Quotient rule: [(x + 1) − x]/(x + 1)² = 1/(x + 1)². At x = 1 this is 1/4."
    },
    {
      "topic": "Differentiation rules",
      "q": "f(x) = (3x − 1)⁴. Find f′(1).",
      "o": [
        "96",
        "32",
        "24",
        "192"
      ],
      "a": 0,
      "e": "f′(x) = 4(3x − 1)³ · 3 = 12(3x − 1)³. At x = 1: 12 × 2³ = 96."
    },
    {
      "topic": "Curve analysis",
      "q": "Find the x-coordinates of the stationary points of y = x³ − 12x.",
      "o": [
        "x = −2 and x = 2",
        "x = 0 and x = 12",
        "x = 2 only",
        "x = 0 and x = 2√3"
      ],
      "a": 0,
      "e": "dy/dx = 3x² − 12 = 0, so x² = 4 and x = ±2."
    },
    {
      "topic": "Curve analysis",
      "q": "y = x³ − 6x² + 5. At which x-value is there a point of inflection?",
      "o": [
        "x = 2",
        "x = 0",
        "x = 4",
        "x = 6"
      ],
      "a": 0,
      "e": "d²y/dx² = 6x − 12 = 0 at x = 2, and it changes sign there (negative to positive)."
    },
    {
      "topic": "Curve analysis",
      "q": "At a stationary point, f″(x) = 0. What can you conclude?",
      "o": [
        "The second derivative test fails, so use the first derivative test",
        "It is a local maximum",
        "It is a local minimum",
        "It must be a point of inflection"
      ],
      "a": 0,
      "e": "f″ = 0 gives no information. For example, y = x⁴ has f″(0) = 0 but a minimum at 0. Check the sign of f′ either side."
    },
    {
      "topic": "Curve analysis",
      "q": "Find the gradient of the normal to y = x² + 3x at x = 1.",
      "o": [
        "−1/5",
        "5",
        "1/5",
        "−5"
      ],
      "a": 0,
      "e": "The tangent gradient is 2(1) + 3 = 5. The normal is perpendicular, so its gradient is −1/5."
    },
    {
      "topic": "Curve analysis",
      "q": "Find the equation of the tangent to y = x³ at x = 2.",
      "o": [
        "y = 12x − 16",
        "y = 12x + 8",
        "y = 3x + 2",
        "y = 12x − 8"
      ],
      "a": 0,
      "e": "The point is (2, 8) and the gradient is 3(2)² = 12. y − 8 = 12(x − 2), so y = 12x − 16."
    },
    {
      "topic": "Implicit, rates and optimization",
      "q": "x² + y² = 25. Find dy/dx at the point (3, 4).",
      "o": [
        "−3/4",
        "3/4",
        "−4/3",
        "4/3"
      ],
      "a": 0,
      "e": "2x + 2y(dy/dx) = 0, so dy/dx = −x/y = −3/4."
    },
    {
      "topic": "Implicit, rates and optimization",
      "q": "xy = 12. Find dy/dx at the point (2, 6).",
      "o": [
        "−3",
        "−1/3",
        "3",
        "6"
      ],
      "a": 0,
      "e": "Product rule: y + x(dy/dx) = 0, so dy/dx = −y/x = −6/2 = −3."
    },
    {
      "topic": "Implicit, rates and optimization",
      "q": "The radius of a sphere increases at 0.5 cm s⁻¹. How fast is the volume increasing when r = 4 cm?",
      "o": [
        "32π cm³ s⁻¹",
        "64π cm³ s⁻¹",
        "8π cm³ s⁻¹",
        "128π/3 cm³ s⁻¹"
      ],
      "a": 0,
      "e": "V = (4/3)πr³, so dV/dr = 4πr². dV/dt = 4π(16)(0.5) = 32π cm³ s⁻¹."
    },
    {
      "topic": "Implicit, rates and optimization",
      "q": "The side of a square grows at 3 cm s⁻¹. How fast is the area growing when the side is 10 cm?",
      "o": [
        "60 cm² s⁻¹",
        "20 cm² s⁻¹",
        "30 cm² s⁻¹",
        "100 cm² s⁻¹"
      ],
      "a": 0,
      "e": "A = s², so dA/dt = 2s(ds/dt) = 2(10)(3) = 60 cm² s⁻¹."
    },
    {
      "topic": "Implicit, rates and optimization",
      "q": "Two positive numbers add up to 20. What is the largest possible value of their product?",
      "o": [
        "100",
        "96",
        "75",
        "400"
      ],
      "a": 0,
      "e": "P = x(20 − x) = 20x − x². P′ = 20 − 2x = 0 at x = 10, and P″ = −2 < 0, so the maximum is 10 × 10 = 100."
    },
    {
      "topic": "Riemann sums and trapezoids",
      "q": "You estimate the integral of f from x = 1 to x = 7 using 4 strips of equal width. What is the strip width?",
      "o": [
        "1.5",
        "2",
        "6",
        "1.75"
      ],
      "a": 0,
      "e": "h = (b − a)/n = (7 − 1)/4 = 1.5."
    },
    {
      "topic": "Riemann sums and trapezoids",
      "q": "Estimate the integral of x² from 0 to 2 using a LEFT Riemann sum with 2 strips.",
      "o": [
        "1",
        "5",
        "3",
        "2"
      ],
      "a": 0,
      "e": "h = 1. Left heights are f(0) = 0 and f(1) = 1, so the sum is 1 × (0 + 1) = 1. (5 is the right sum.)"
    },
    {
      "topic": "Riemann sums and trapezoids",
      "q": "Estimate the integral of x² from 0 to 2 using the trapezoidal rule with 2 strips.",
      "o": [
        "3",
        "8/3",
        "2.5",
        "6"
      ],
      "a": 0,
      "e": "(h/2)[f(0) + 2f(1) + f(2)] = (1/2)(0 + 2 + 4) = 3. The exact value is 8/3, so this is an overestimate."
    },
    {
      "topic": "Riemann sums and trapezoids",
      "q": "f is increasing on the interval. A LEFT Riemann sum for the integral of f will be:",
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
      "q": "f is concave up on the interval. The trapezoidal rule for the integral of f will be:",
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
      "topic": "Integration",
      "q": "Find ∫(6x² − 4x + 3) dx.",
      "o": [
        "2x³ − 2x² + 3x + C",
        "12x − 4 + C",
        "2x³ − 4x² + 3x + C",
        "6x³ − 4x² + 3x + C"
      ],
      "a": 0,
      "e": "Add one to each power and divide by the new power: 6x³/3 − 4x²/2 + 3x + C."
    },
    {
      "topic": "Integration",
      "q": "Evaluate the integral of (2x + 1) from x = 1 to x = 3.",
      "o": [
        "10",
        "12",
        "8",
        "14"
      ],
      "a": 0,
      "e": "[x² + x] from 1 to 3 = (9 + 3) − (1 + 1) = 12 − 2 = 10."
    },
    {
      "topic": "Integration",
      "q": "Find ∫e³ˣ dx.",
      "o": [
        "(1/3)e³ˣ + C",
        "3e³ˣ + C",
        "e³ˣ + C",
        "e⁴ˣ/4 + C"
      ],
      "a": 0,
      "e": "Differentiating e³ˣ gives 3e³ˣ, so you must divide by 3 when integrating."
    },
    {
      "topic": "Integration",
      "q": "Use u = x² + 1 to find ∫2x(x² + 1)⁵ dx.",
      "o": [
        "(x² + 1)⁶/6 + C",
        "(x² + 1)⁶ + C",
        "(x² + 1)⁶/3 + C",
        "x²(x² + 1)⁶/6 + C"
      ],
      "a": 0,
      "e": "du = 2x dx, so the integral becomes ∫u⁵ du = u⁶/6 + C = (x² + 1)⁶/6 + C."
    },
    {
      "topic": "Integration",
      "q": "Use integration by parts to find ∫xeˣ dx.",
      "o": [
        "xeˣ − eˣ + C",
        "xeˣ + eˣ + C",
        "x²eˣ/2 + C",
        "eˣ + C"
      ],
      "a": 0,
      "e": "Let u = x and dv = eˣ dx. Then ∫xeˣ dx = xeˣ − ∫eˣ dx = xeˣ − eˣ + C."
    }
  ]
});
