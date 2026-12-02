"""Source for packs/math11r-u1u2-review.js. Maths goes inside \\( ... \\) and is typeset by KaTeX.
   Run: python3 tools/src_math11r_u1u2.py  (writes the pack and the .json upload copy)
   Notation follows the Grade 11 Regular decks: (x-h)^2 = 4p(y-k) parabolas, a^2 = b^2 + c^2 ellipses,
   c^2 = a^2 + b^2 hyperbolas, X ~ B(n, p), X ~ N(mu, sigma^2), 68-95-99.7 rule. The Unit 2 test is
   non-calculator, so the numbers here work without one. No items copied from the unit tests."""
import json, pathlib

T1, T2, T3, T4, T5 = ("Cutting the cone and classifying", "Circles", "Parabolas", "Ellipses", "Hyperbolas")
T6, T7, T8, T9 = ("Mean, variance and standard deviation", "Discrete random variables",
                  "Binomial distribution", "Normal distribution")

def mc(topic, q, right, wrong, e, keep=False):
    d = {"topic": topic, "q": q, "o": [right] + wrong, "a": 0, "e": e}
    if keep: d["keepOrder"] = True
    return d

def op(topic, q, model):
    return {"topic": topic, "type": "open", "q": q, "model": model}

Q = [
    # ---------- Cutting the cone and classifying ----------
    mc(T1, "A plane cuts one nappe of a double cone at right angles to the axis, and does not pass through the vertex. Which conic is formed?",
       "Circle", ["Ellipse", "Parabola", "Hyperbola"],
       "A plane perpendicular to the axis cuts a circle. Tilt it a little and the circle becomes an ellipse."),
    mc(T1, "A plane cuts a double cone parallel to the generator (the slanted edge) of the cone. Which conic is formed?",
       "Parabola", ["Circle", "Ellipse", "Hyperbola"],
       "Parallel to the generator gives a parabola: the curve never closes, and it only cuts one nappe."),
    mc(T1, "A plane cuts a double cone parallel to its axis, so it cuts both nappes. Which conic is formed?",
       "Hyperbola", ["Parabola", "Ellipse", "Two parallel lines"],
       "Cutting both nappes gives two separate branches, which is a hyperbola."),
    mc(T1, "A plane passes through the vertex of a double cone and is parallel to the axis. What degenerate conic is formed?",
       "Two intersecting lines", ["A single point", "A single line", "Two parallel lines"],
       "This is the degenerate hyperbola: the two branches shrink down to two lines crossing at the vertex."),
    mc(T1, r"Classify the conic \(4x^2+9y^2-16x+18y-11=0\).",
       "Ellipse", ["Circle", "Parabola", "Hyperbola"],
       r"Both squared terms are there with the same sign but different coefficients (\(4\ne 9\)), so it is an ellipse."),
    mc(T1, r"Classify the conic \(3x^2-5y^2+6x-2=0\).",
       "Hyperbola", ["Ellipse", "Parabola", "Circle"],
       r"The \(x^2\) and \(y^2\) terms have opposite signs, so it is a hyperbola."),
    mc(T1, r"Classify the conic \(y^2-8x+2y+1=0\).",
       "Parabola", ["Circle", "Hyperbola", "Ellipse"],
       r"Only one variable is squared (\(y^2\), no \(x^2\)), so it is a parabola."),
    mc(T1, r"Classify the conic \(2x^2+2y^2-8x+4y-1=0\).",
       "Circle", ["Ellipse", "Parabola", "Hyperbola"],
       r"The \(x^2\) and \(y^2\) coefficients are equal (both 2), so it is a circle."),
    mc(T1, r"In general form \(Ax^2+Cy^2+Dx+Ey+F=0\), which condition tells you the conic is a hyperbola?",
       r"\(A\) and \(C\) have opposite signs", [r"\(A=C\)", r"\(A\) and \(C\) have the same sign but \(A\ne C\)", r"\(A=0\) or \(C=0\)"],
       r"Opposite signs means hyperbola. \(A=C\) is a circle, same sign is an ellipse, and one of them zero is a parabola."),

    # ---------- Circles ----------
    mc(T2, r"Find the centre and radius of \((x-3)^2+(y+5)^2=49\).",
       r"Centre \((3,-5)\), radius \(7\)", [r"Centre \((-3,5)\), radius \(7\)", r"Centre \((3,-5)\), radius \(49\)", r"Centre \((3,5)\), radius \(7\)"],
       r"Standard form is \((x-h)^2+(y-k)^2=r^2\), so \(h=3,\ k=-5\) and \(r=\sqrt{49}=7\). Watch for: the signs flip inside the brackets."),
    mc(T2, r"Which is the equation of the circle with centre \((-2,4)\) and radius \(3\)?",
       r"\((x+2)^2+(y-4)^2=9\)", [r"\((x-2)^2+(y+4)^2=9\)", r"\((x+2)^2+(y-4)^2=3\)", r"\((x-2)^2+(y-4)^2=9\)"],
       r"Substitute \(h=-2,\ k=4,\ r=3\): \((x-(-2))^2+(y-4)^2=3^2\)."),
    mc(T2, r"Complete the square to find the centre and radius of \(x^2+y^2+8x-2y-8=0\).",
       r"Centre \((-4,1)\), radius \(5\)", [r"Centre \((4,-1)\), radius \(5\)", r"Centre \((-4,1)\), radius \(\sqrt{8}\)", r"Centre \((-8,2)\), radius \(25\)"],
       r"\((x^2+8x+16)+(y^2-2y+1)=8+16+1\), so \((x+4)^2+(y-1)^2=25\)."),
    mc(T2, r"A diameter of a circle joins \((-1,2)\) and \((7,8)\). Find the equation of the circle.",
       r"\((x-3)^2+(y-5)^2=25\)", [r"\((x-3)^2+(y-5)^2=100\)", r"\((x-4)^2+(y-3)^2=25\)", r"\((x+3)^2+(y+5)^2=25\)"],
       r"Centre is the midpoint \((3,5)\). The diameter is \(\sqrt{8^2+6^2}=10\), so \(r=5\) and \(r^2=25\)."),
    mc(T2, r"The circle \(x^2+y^2=16\) is translated 4 units right and 1 unit down. Write the new equation.",
       r"\((x-4)^2+(y+1)^2=16\)", [r"\((x+4)^2+(y-1)^2=16\)", r"\((x-4)^2+(y-1)^2=16\)", r"\((x-1)^2+(y+4)^2=16\)"],
       r"Right 4 means \(h=4\) and down 1 means \(k=-1\). The radius stays 4."),
    mc(T2, r"State the domain and range of the circle \((x-2)^2+(y+1)^2=9\).",
       r"Domain \(-1\le x\le 5\), range \(-4\le y\le 2\)", [r"Domain \(-4\le x\le 2\), range \(-1\le y\le 5\)", r"Domain \(-7\le x\le 11\), range \(-10\le y\le 8\)", r"Domain \(-3\le x\le 3\), range \(-3\le y\le 3\)"],
       r"Centre \((2,-1)\), radius 3. Go 3 left and right of \(x=2\), and 3 down and up from \(y=-1\)."),
    mc(T2, r"For what value of \(k\) does \(x^2+y^2-4x+6y+k=0\) describe a circle with radius 5?",
       r"\(k=-12\)", [r"\(k=12\)", r"\(k=-38\)", r"\(k=13\)"],
       r"Completing the square gives \((x-2)^2+(y+3)^2=13-k\). We need \(13-k=25\), so \(k=-12\)."),
    op(T2, r"Find the centre and radius of \(x^2+y^2-10x+4y+20=0\). Show your completing the square.",
       r"\((x^2-10x+25)+(y^2+4y+4)=-20+25+4\)" "\n"
       r"\((x-5)^2+(y+2)^2=9\)" "\n"
       r"Centre \((5,-2)\), radius \(3\)." "\n"
       r"Watch for: add the same numbers (25 and 4) to both sides."),

    # ---------- Parabolas ----------
    mc(T3, r"Find the vertex and the direction of opening of \((y-2)^2=-12(x+1)\).",
       r"Vertex \((-1,2)\), opens left", [r"Vertex \((1,-2)\), opens left", r"Vertex \((-1,2)\), opens down", r"Vertex \((2,-1)\), opens right"],
       r"Form \((y-k)^2=4p(x-h)\) with \(h=-1,\ k=2\). \(y\) is squared, so it opens sideways, and \(4p=-12<0\) means left."),
    mc(T3, r"Find the focus of the parabola \(x^2=8y\).",
       r"\((0,2)\)", [r"\((0,8)\)", r"\((2,0)\)", r"\((0,-2)\)"],
       r"\(4p=8\), so \(p=2\). It opens up, so the focus is 2 units above the vertex: \((0,2)\)."),
    mc(T3, r"Find the directrix of the parabola \(y^2=20x\).",
       r"\(x=-5\)", [r"\(x=5\)", r"\(y=-5\)", r"\(x=-20\)"],
       r"\(4p=20\), so \(p=5\). It opens right, so the directrix is the vertical line 5 units to the left: \(x=-5\)."),
    mc(T3, r"A parabola has its vertex at the origin and focus \((0,-3)\). Find its equation.",
       r"\(x^2=-12y\)", [r"\(y^2=-12x\)", r"\(x^2=-3y\)", r"\(x^2=12y\)"],
       r"The focus is below the vertex, so it opens down and \(p=-3\). \(x^2=4py=-12y\)."),
    mc(T3, r"A parabola has its vertex at the origin, the \(y\)-axis as its axis, and passes through \((6,3)\). Find its equation.",
       r"\(x^2=12y\)", [r"\(y^2=12x\)", r"\(x^2=2y\)", r"\(x^2=3y\)"],
       r"Use \(x^2=4py\): \(36=4p(3)\), so \(4p=12\)."),
    mc(T3, r"Find the focus of \((x-4)^2=6(y+1)\).",
       r"\((4,\,0.5)\)", [r"\((4,\,2)\)", r"\((4,\,-2.5)\)", r"\((5.5,\,-1)\)"],
       r"Vertex \((4,-1)\). \(4p=6\), so \(p=1.5\). It opens up, so add 1.5 to the \(y\)-coordinate: \((4,0.5)\)."),
    mc(T3, "A satellite dish is a parabola 8 feet wide and 1 foot deep. How far from the vertex should the receiver (the focus) be placed?",
       "4 feet", ["1 foot", "2 feet", "16 feet"],
       r"Put the vertex at the origin: \(x^2=4py\) passes through \((4,1)\). \(16=4p\), so \(p=4\)."),
    op(T3, r"Write the equation of the parabola with vertex \((2,-3)\) that opens up and passes through \((6,1)\).",
       r"Opens up, so use \((x-h)^2=4p(y-k)\): \((x-2)^2=4p(y+3)\)." "\n"
       r"Substitute \((6,1)\): \(16=4p(4)\), so \(p=1\)." "\n"
       r"\((x-2)^2=4(y+3)\)" "\n"
       r"Watch for: substitute the point after you put in the vertex, then solve for \(p\)."),

    # ---------- Ellipses ----------
    mc(T4, r"Find the vertices of the ellipse \(\dfrac{x^2}{25}+\dfrac{y^2}{9}=1\).",
       r"\((\pm 5,0)\)", [r"\((0,\pm 5)\)", r"\((\pm 25,0)\)", r"\((\pm 3,0)\)"],
       r"The larger denominator (25) is under \(x^2\), so the major axis is horizontal and \(a=5\)."),
    mc(T4, r"Find the foci of the ellipse \(\dfrac{x^2}{25}+\dfrac{y^2}{9}=1\).",
       r"\((\pm 4,0)\)", [r"\((\pm\sqrt{34},0)\)", r"\((0,\pm 4)\)", r"\((\pm 3,0)\)"],
       r"For an ellipse \(c^2=a^2-b^2=25-9=16\), so \(c=4\). The foci lie on the major axis."),
    mc(T4, r"For \(\dfrac{x^2}{16}+\dfrac{y^2}{36}=1\), describe the major axis.",
       r"Vertical, length 12", [r"Horizontal, length 8", r"Vertical, length 6", r"Horizontal, length 12"],
       r"The larger denominator (36) is under \(y^2\), so the major axis is vertical. \(a=6\), so the length is \(2a=12\)."),
    mc(T4, r"Find the centre of \(\dfrac{(x+1)^2}{9}+\dfrac{(y-4)^2}{4}=1\).",
       r"\((-1,4)\)", [r"\((1,-4)\)", r"\((-1,-4)\)", r"\((9,4)\)"],
       r"Read \(h\) and \(k\) from \((x-h)\) and \((y-k)\): \(h=-1,\ k=4\)."),
    mc(T4, "An ellipse has centre at the origin, a vertical major axis of length 14, and a minor axis of length 8. Find its equation.",
       r"\(\dfrac{x^2}{16}+\dfrac{y^2}{49}=1\)", [r"\(\dfrac{x^2}{49}+\dfrac{y^2}{16}=1\)", r"\(\dfrac{x^2}{64}+\dfrac{y^2}{196}=1\)", r"\(\dfrac{x^2}{8}+\dfrac{y^2}{14}=1\)"],
       r"Halve the lengths: \(a=7,\ b=4\). Vertical major axis, so \(a^2=49\) goes under \(y^2\)."),
    mc(T4, r"Which relation connects \(a\), \(b\) and \(c\) for an ellipse?",
       r"\(a^2=b^2+c^2\)", [r"\(c^2=a^2+b^2\)", r"\(b^2=a^2+c^2\)", r"\(a=b+c\)"],
       r"For an ellipse \(a\) is the biggest, so \(a^2=b^2+c^2\). Watch for: \(c^2=a^2+b^2\) is the hyperbola."),
    mc(T4, r"Find the eccentricity of \(\dfrac{x^2}{100}+\dfrac{y^2}{36}=1\).",
       r"\(0.8\)", [r"\(0.6\)", r"\(1.25\)", r"\(\dfrac{36}{100}\)"],
       r"\(c^2=100-36=64\), so \(c=8\) and \(e=\dfrac{c}{a}=\dfrac{8}{10}=0.8\). An ellipse always has \(0<e<1\)."),
    mc(T4, "A semi-elliptical arch is 40 m wide and 12 m high at the centre. How high is the arch 12 m from the centre?",
       "9.6 m", ["7.2 m", "10.8 m", "8 m"],
       r"\(\dfrac{x^2}{400}+\dfrac{y^2}{144}=1\). At \(x=12\): \(\dfrac{y^2}{144}=1-\dfrac{144}{400}=\dfrac{16}{25}\), so \(y=12\times\dfrac{4}{5}=9.6\)."),
    op(T4, r"Write \(16x^2+25y^2=400\) in standard form. Then state the vertices and the foci.",
       r"Divide by 400: \(\dfrac{x^2}{25}+\dfrac{y^2}{16}=1\)." "\n"
       r"\(a=5,\ b=4\), major axis horizontal, so the vertices are \((\pm 5,0)\)." "\n"
       r"\(c^2=25-16=9\), so \(c=3\) and the foci are \((\pm 3,0)\)." "\n"
       r"Watch for: the right-hand side must be 1 before you read off \(a\) and \(b\)."),

    # ---------- Hyperbolas ----------
    mc(T5, r"Find the vertices of the hyperbola \(\dfrac{x^2}{16}-\dfrac{y^2}{9}=1\).",
       r"\((\pm 4,0)\)", [r"\((0,\pm 3)\)", r"\((\pm 5,0)\)", r"\((\pm 16,0)\)"],
       r"The positive term is \(x^2\), so it opens left and right, and \(a=4\)."),
    mc(T5, r"Find the foci of \(\dfrac{x^2}{16}-\dfrac{y^2}{9}=1\).",
       r"\((\pm 5,0)\)", [r"\((\pm\sqrt{7},0)\)", r"\((0,\pm 5)\)", r"\((\pm 4,0)\)"],
       r"For a hyperbola \(c^2=a^2+b^2=16+9=25\), so \(c=5\)."),
    mc(T5, r"Find the asymptotes of \(\dfrac{x^2}{16}-\dfrac{y^2}{9}=1\).",
       r"\(y=\pm\dfrac{3}{4}x\)", [r"\(y=\pm\dfrac{4}{3}x\)", r"\(y=\pm\dfrac{9}{16}x\)", r"\(y=\pm 3x\)"],
       r"For \(\dfrac{x^2}{a^2}-\dfrac{y^2}{b^2}=1\) the asymptotes are \(y=\pm\dfrac{b}{a}x\), the diagonals of the central rectangle."),
    mc(T5, r"Describe the hyperbola \(\dfrac{y^2}{25}-\dfrac{x^2}{4}=1\).",
       r"Opens up and down, vertices \((0,\pm 5)\)", [r"Opens left and right, vertices \((\pm 5,0)\)", r"Opens up and down, vertices \((0,\pm 2)\)", r"Opens left and right, vertices \((\pm 2,0)\)"],
       r"The positive term is \(y^2\), so the branches open up and down, and \(a=5\)."),
    mc(T5, r"A hyperbola has vertices \((0,\pm 4)\) and foci \((0,\pm 5)\). Find its equation.",
       r"\(\dfrac{y^2}{16}-\dfrac{x^2}{9}=1\)", [r"\(\dfrac{x^2}{16}-\dfrac{y^2}{9}=1\)", r"\(\dfrac{y^2}{16}-\dfrac{x^2}{41}=1\)", r"\(\dfrac{y^2}{16}+\dfrac{x^2}{9}=1\)"],
       r"\(a=4,\ c=5\), so \(b^2=c^2-a^2=9\). The vertices are on the \(y\)-axis, so \(y^2\) comes first."),
    mc(T5, r"Find the centre and vertices of \(\dfrac{(x-2)^2}{9}-\dfrac{(y+1)^2}{16}=1\).",
       r"Centre \((2,-1)\), vertices \((5,-1)\) and \((-1,-1)\)", [r"Centre \((2,-1)\), vertices \((2,3)\) and \((2,-5)\)", r"Centre \((-2,1)\), vertices \((1,1)\) and \((-5,1)\)", r"Centre \((2,-1)\), vertices \((11,-1)\) and \((-7,-1)\)"],
       r"\(a=3\) and the \(x\) term is positive, so move 3 left and right from \((2,-1)\)."),
    mc(T5, "Which statement is the definition of a hyperbola?",
       "The difference of the distances from any point to the two foci is constant",
       ["The sum of the distances from any point to the two foci is constant",
        "Every point is the same distance from the focus and the directrix",
        "Every point is the same distance from the centre"],
       r"Difference is constant (equal to \(2a\)) for a hyperbola. The sum is an ellipse, focus and directrix is a parabola, and same distance from the centre is a circle."),
    mc(T5, "Two listening stations are 26 km apart. A sound reaches one station later, showing the source is 10 km farther from it than from the other station. With the stations on the x-axis and the centre at the origin, which hyperbola does the source lie on?",
       r"\(\dfrac{x^2}{25}-\dfrac{y^2}{144}=1\)", [r"\(\dfrac{x^2}{100}-\dfrac{y^2}{576}=1\)", r"\(\dfrac{x^2}{169}-\dfrac{y^2}{25}=1\)", r"\(\dfrac{x^2}{25}+\dfrac{y^2}{144}=1\)"],
       r"The difference of distances is \(2a=10\), so \(a=5\). The stations are the foci, so \(2c=26\) and \(c=13\). \(b^2=169-25=144\)."),
    op(T5, r"For \(\dfrac{(y-3)^2}{4}-\dfrac{(x+1)^2}{9}=1\), state the centre, the vertices and the equations of the asymptotes.",
       r"Centre \((-1,3)\). The \(y\) term is positive, so it opens up and down with \(a=2,\ b=3\)." "\n"
       r"Vertices: \((-1,5)\) and \((-1,1)\)." "\n"
       r"Asymptotes: \(y-3=\pm\dfrac{2}{3}(x+1)\)." "\n"
       r"Watch for: when it opens up and down the slope is \(\dfrac{a}{b}\), the number under \(y\) over the number under \(x\) (square-rooted)."),

    # ---------- Mean, variance and standard deviation ----------
    mc(T6, "Find the mean of 4, 6, 7, 9, 9.",
       r"\(7\)", [r"\(9\)", r"\(6.5\)", r"\(8\)"],
       r"\(\dfrac{4+6+7+9+9}{5}=\dfrac{35}{5}=7\)."),
    mc(T6, "Find the population variance of 2, 4, 6, 8.",
       r"\(5\)", [r"\(\sqrt{5}\)", r"\(20\)", r"\(\dfrac{20}{3}\)"],
       r"Mean \(=5\). Squared deviations: \(9+1+1+9=20\). Population variance \(=\dfrac{20}{4}=5\)."),
    mc(T6, r"A data set has variance \(2.25\). What is its standard deviation?",
       r"\(1.5\)", [r"\(5.0625\)", r"\(1.125\)", r"\(0.15\)"],
       r"Standard deviation \(=\sqrt{\text{variance}}=\sqrt{2.25}=1.5\)."),
    mc(T6, r"\(x\): 1, 2, 3 with frequencies 3, 4, 3. Find the mean.",
       r"\(2\)", [r"\(3.33\)", r"\(6\)", r"\(1.8\)"],
       r"\(\bar{x}=\dfrac{\sum fx}{\sum f}=\dfrac{3+8+9}{10}=2\). Watch for: divide by the total frequency, not by the number of columns."),
    mc(T6, "Which formula gives the population variance?",
       r"\(\dfrac{\sum x^2}{n}-\bar{x}^2\)", [r"\(\dfrac{\sum x^2}{n}-\bar{x}\)", r"\(\left(\dfrac{\sum x}{n}\right)^2-\bar{x}^2\)", r"\(\sqrt{\dfrac{\sum x^2}{n}}-\bar{x}\)"],
       r"\(\sigma^2=\dfrac{\sum x^2}{n}-\bar{x}^2\): the mean of the squares minus the square of the mean."),
    mc(T6, "Class A and Class B have the same mean test score. Class B has a larger standard deviation. What does this tell you?",
       "Class B's scores are more spread out from the mean", ["Class B scored higher on average", "Class B has more students", "Class B's scores are closer together"],
       "Standard deviation measures spread around the mean. It says nothing about the average or the class size."),
    mc(T6, "For grouped data, which value do you use for the class 20 to 29 when you estimate the mean?",
       r"The midpoint, \(24.5\)", [r"The lower bound, \(20\)", r"The upper bound, \(29\)", r"The class width, \(10\)"],
       r"Use the midpoint \(\dfrac{20+29}{2}=24.5\) as \(x\), then work out \(\sum fx\) as normal."),
    op(T6, r"Find the population variance and standard deviation of 3, 5, 5, 7.",
       r"Mean \(=\dfrac{20}{4}=5\)." "\n"
       r"\(\sum x^2=9+25+25+49=108\), so \(\sigma^2=\dfrac{108}{4}-5^2=27-25=2\)." "\n"
       r"\(\sigma=\sqrt{2}\approx 1.41\)." "\n"
       r"Watch for: square the mean, not the total."),

    # ---------- Discrete random variables ----------
    mc(T7, r"\(X\) takes values 1, 2, 3, 4 with probabilities 0.2, 0.3, \(k\), 0.1. Find \(k\).",
       r"\(0.4\)", [r"\(0.6\)", r"\(0.3\)", r"\(0.25\)"],
       r"The probabilities must add to 1: \(0.2+0.3+k+0.1=1\), so \(k=0.4\)."),
    mc(T7, r"\(X\) takes values 0, 1, 2 with probabilities 0.5, 0.3, 0.2. Find \(E(X)\).",
       r"\(0.7\)", [r"\(1\)", r"\(0.33\)", r"\(1.5\)"],
       r"\(E(X)=\sum xP(X=x)=0(0.5)+1(0.3)+2(0.2)=0.7\)."),
    mc(T7, r"\(P(X=x)=kx\) for \(x=1,2,3,4\). Find \(k\).",
       r"\(0.1\)", [r"\(0.25\)", r"\(\dfrac{1}{4}\)", r"\(10\)"],
       r"\(k+2k+3k+4k=10k=1\), so \(k=0.1\)."),
    mc(T7, "A game costs $4 to play. You win $20 with probability 0.1, and otherwise win nothing. What is the expected profit per game?",
       "Lose $2", ["Win $2", "Win $16", "Break even"],
       r"Expected winnings \(=20\times 0.1=\$2\). Take off the \$4 cost: \(2-4=-\$2\). The game is not fair."),
    mc(T7, "Which of these is a discrete random variable?",
       "The number of goals scored in a match", ["The height of a student", "The time taken to run 100 m", "The mass of an apple"],
       "Discrete variables are counted (0, 1, 2, ...). Height, time and mass are measured, so they are continuous."),
    mc(T7, "Which list of probabilities could make a valid probability distribution?",
       "0.25, 0.4, 0.35", ["0.5, 0.4, 0.3", "0.6, 0.5, −0.1", "0.2, 0.2, 0.2"],
       "Each probability must be between 0 and 1, and they must add to exactly 1."),
    mc(T7, "The probability of winning a prize at a stall is 0.15. A player plays 60 times. What is the expected number of wins?",
       r"\(9\)", [r"\(15\)", r"\(6\)", r"\(0.15\)"],
       r"Expected frequency \(=np=60\times 0.15=9\)."),
    mc(T7, r"\(X\) takes values 0 and 2, each with probability 0.5. Find \(\text{Var}(X)\).",
       r"\(1\)", [r"\(2\)", r"\(0\)", r"\(4\)"],
       r"\(E(X)=1\), \(E(X^2)=0(0.5)+4(0.5)=2\). \(\text{Var}(X)=E(X^2)-[E(X)]^2=2-1=1\)."),
    op(T7, r"\(X\) takes values 1, 2, 3 with probabilities 0.2, \(a\), \(b\). Given \(E(X)=2.1\), find \(a\) and \(b\).",
       r"Sum to 1: \(0.2+a+b=1\), so \(a+b=0.8\)." "\n"
       r"Expected value: \(0.2+2a+3b=2.1\), so \(2a+3b=1.9\)." "\n"
       r"Double the first: \(2a+2b=1.6\). Subtract: \(b=0.3\), then \(a=0.5\)." "\n"
       r"Watch for: you always get one equation from the total and one from \(E(X)\)."),

    # ---------- Binomial distribution ----------
    mc(T8, "Which situation can be modeled by a binomial distribution?",
       "Rolling a fair die 12 times and counting the number of sixes",
       ["Rolling a die until a six appears and counting the rolls",
        "Picking 3 cards from a deck without replacement and counting the hearts",
        "Measuring the heights of 12 students"],
       "Binomial needs a fixed number of trials, two outcomes, a constant probability and independent trials. The die rolls meet all four."),
    mc(T8, r"Each seed has a probability of 0.9 of germinating, independently. 20 seeds are planted and \(X\) is the number that germinate. Write the distribution of \(X\).",
       r"\(X\sim B(20,\,0.9)\)", [r"\(X\sim B(0.9,\,20)\)", r"\(X\sim B(20,\,0.1)\)", r"\(X\sim N(20,\,0.9)\)"],
       r"\(B(n,p)\): \(n\) is the number of trials (20) and \(p\) is the probability of a success (0.9)."),
    mc(T8, r"\(X\sim B(4,\,0.5)\). Find \(P(X=2)\).",
       r"\(\dfrac{3}{8}\)", [r"\(\dfrac{1}{4}\)", r"\(\dfrac{1}{2}\)", r"\(\dfrac{1}{16}\)"],
       r"\(\binom{4}{2}(0.5)^2(0.5)^2=6\times\dfrac{1}{16}=\dfrac{3}{8}\)."),
    mc(T8, r"\(X\sim B(3,\,0.2)\). Find \(P(X=0)\).",
       r"\(0.512\)", [r"\(0.008\)", r"\(0\)", r"\(0.8\)"],
       r"\(P(X=0)=(0.8)^3=0.512\). No successes means every trial is a failure."),
    mc(T8, r"\(X\sim B(40,\,0.25)\). Find the mean of \(X\).",
       r"\(10\)", [r"\(7.5\)", r"\(40.25\)", r"\(160\)"],
       r"\(E(X)=np=40\times 0.25=10\)."),
    mc(T8, r"\(X\sim B(50,\,0.2)\). Find the variance of \(X\).",
       r"\(8\)", [r"\(10\)", r"\(\sqrt{8}\)", r"\(2\)"],
       r"\(\text{Var}(X)=np(1-p)=50\times 0.2\times 0.8=8\). Watch for: the standard deviation would be \(\sqrt{8}\)."),
    mc(T8, r"A fair coin is tossed 3 times. Find the probability of at least one head.",
       r"\(\dfrac{7}{8}\)", [r"\(\dfrac{1}{8}\)", r"\(\dfrac{3}{8}\)", r"\(\dfrac{1}{2}\)"],
       r"\(P(X\ge 1)=1-P(X=0)=1-\left(\dfrac{1}{2}\right)^3=\dfrac{7}{8}\)."),
    mc(T8, r"Your calculator's Binomial CD gives \(P(X\le x)\). Which expression equals \(P(X>3)\)?",
       r"\(1-P(X\le 3)\)", [r"\(1-P(X\le 4)\)", r"\(P(X\le 3)\)", r"\(1-P(X\le 2)\)"],
       r"\(X>3\) means 4 or more, so take away everything up to and including 3."),
    mc(T8, r"Which calculator function finds \(P(X=6)\) for \(X\sim B(15,\,0.4)\)?",
       "Binomial PD", ["Binomial CD", "Normal CD", "Inverse Normal"],
       "PD gives the probability of one exact value. CD gives the cumulative probability up to a value."),
    op(T8, r"\(X\sim B(5,\,0.4)\). Find \(P(X=2)\) without the distribution function on your calculator.",
       r"\(P(X=2)=\binom{5}{2}(0.4)^2(0.6)^3\)" "\n"
       r"\(=10\times 0.16\times 0.216\)" "\n"
       r"\(=0.3456\)" "\n"
       r"Watch for: the powers add to \(n\) (here \(2+3=5\))."),

    # ---------- Normal distribution ----------
    mc(T9, "In a normal distribution, roughly what percentage of the data lies within one standard deviation of the mean?",
       "68%", ["95%", "99.7%", "50%"],
       "The 68-95-99.7 rule: about 68% within 1 SD, 95% within 2 SD, and 99.7% within 3 SD."),
    mc(T9, r"\(X\sim N(50,\,16)\). What is the standard deviation of \(X\)?",
       r"\(4\)", [r"\(16\)", r"\(50\)", r"\(8\)"],
       r"\(N(\mu,\sigma^2)\): the second number is the variance, so \(\sigma=\sqrt{16}=4\)."),
    mc(T9, r"\(X\sim N(70,\,5^2)\). Use the 68-95-99.7 rule to estimate \(P(X>80)\).",
       r"\(0.025\)", [r"\(0.05\)", r"\(0.16\)", r"\(0.0015\)"],
       r"80 is 2 SD above the mean. 95% lies within 2 SD, so 5% is outside, split equally: 2.5% above 80."),
    mc(T9, "A test has mean 70 and standard deviation 8. Find the z-score of a mark of 82.",
       r"\(1.5\)", [r"\(12\)", r"\(-1.5\)", r"\(0.67\)"],
       r"\(z=\dfrac{x-\mu}{\sigma}=\dfrac{82-70}{8}=1.5\), so the mark is 1.5 standard deviations above the mean."),
    mc(T9, r"\(X\) is normally distributed with mean \(\mu\). Find \(P(X<\mu)\).",
       r"\(0.5\)", [r"\(0.68\)", r"\(0.34\)", r"\(1\)"],
       "The normal curve is symmetrical about the mean, so half the area is on each side."),
    mc(T9, r"Two normal curves have the same mean. Curve B has a larger \(\sigma\) than curve A. How does curve B look?",
       "Wider and with a lower peak", ["Narrower and with a higher peak", "Moved to the right", "Exactly the same shape"],
       "More spread means the area of 1 is stretched wider, so the peak must be lower. The centre stays the same."),
    mc(T9, r"\(X\) is a continuous random variable. Find \(P(X=12)\).",
       r"\(0\)", [r"\(1\)", r"\(0.5\)", "It depends on the mean"],
       "For a continuous variable, probability is an area. A single value has no width, so its probability is 0."),
    mc(T9, "Heights are normally distributed with mean 160 cm and standard deviation 6 cm. About what percentage are between 148 cm and 172 cm?",
       "95%", ["68%", "99.7%", "47.5%"],
       r"148 and 172 are each 12 cm, or 2 SD, from the mean. About 95% lies within 2 SD."),
    mc(T9, "Scores are normally distributed with mean 60. About 16% of students scored above 72. Estimate the standard deviation.",
       r"\(12\)", [r"\(6\)", r"\(16\)", r"\(24\)"],
       r"16% above means 72 is 1 SD above the mean (50% − 34% = 16%). So \(\sigma=72-60=12\)."),
    op(T9, r"Bags of rice have masses \(X\sim N(500,\,10^2)\) grams. Use the 68-95-99.7 rule to estimate \(P(480<X<510)\).",
       r"480 is 2 SD below the mean and 510 is 1 SD above." "\n"
       r"From 480 to 500: half of 95%, which is 47.5%." "\n"
       r"From 500 to 510: half of 68%, which is 34%." "\n"
       r"Total: \(47.5\%+34\%=81.5\%\), so \(P\approx 0.815\)." "\n"
       r"Watch for: sketch the curve and split it at the mean."),
]

pack = {"id": "math11r-u1u2", "subject": "Maths (Grade 11)", "title": "Grade 11 Regular Maths: Units 1 and 2 Review",
        "subtitle": "Conic Sections · Probability Distributions", "questions": Q}
root = pathlib.Path(__file__).resolve().parent.parent
body = json.dumps(pack, ensure_ascii=False, indent=2)
(root / "packs/math11r-u1u2-review.js").write_text(
    "/* Box Blast question pack: Grade 11 Regular Maths, Units 1 and 2 review (Conic Sections, Probability Distributions).\n"
    "   Maths inside \\( ... \\) is typeset by KaTeX.\n"
    "   Edit tools/src_math11r_u1u2.py, not this file. No items copied from the unit tests. */\n"
    "window.BOX_BLAST_PACKS = window.BOX_BLAST_PACKS || [];\nwindow.BOX_BLAST_PACKS.push(" + body + ");\n", encoding="utf-8")
(root / "dist/MATH_G11R_U1U2_BoxBlast_Pack.json").write_text(body, encoding="utf-8")
print(len(Q), "questions,", sum(q.get("type") == "open" for q in Q), "open")
