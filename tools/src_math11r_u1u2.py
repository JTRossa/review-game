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
    mc(T1, "What is the eccentricity of every circle?",
       r"\(0\)", [r"\(1\)", r"Between 0 and 1", r"Greater than 1"],
       r"For a circle the foci meet at the centre, so \(c=0\) and \(e=\dfrac{c}{a}=0\)."),
    mc(T1, "What is the eccentricity of every parabola?",
       r"\(1\)", [r"\(0\)", r"Between 0 and 1", r"Greater than 1"],
       "Every point on a parabola is the same distance from the focus and the directrix, so the eccentricity is exactly 1."),
    mc(T1, "A horizontal plane passes through the vertex of a double cone. What degenerate conic is formed?",
       "A single point", ["Two intersecting lines", "A single line", "A circle"],
       "This is the degenerate circle: the plane only touches the cone at the vertex."),
    mc(T1, "An ellipse has eccentricity close to 0. What does it look like?",
       "Almost a circle", ["Long and thin", "Almost a parabola", "Two branches"],
       r"\(e=\dfrac{c}{a}\). When \(e\) is near 0 the foci are close to the centre, so the ellipse is nearly round."),
    mc(T1, r"In general form \(Ax^2+Cy^2+Dx+Ey+F=0\), which condition tells you the conic is a hyperbola?",
       r"\(A\) and \(C\) have opposite signs", [r"\(A=C\)", r"\(A\) and \(C\) have the same sign but \(A\ne C\)", r"\(A=0\) or \(C=0\)"],
       r"Opposite signs means hyperbola. \(A=C\) is a circle, same sign is an ellipse, and one of them zero is a parabola."),

    # ---------- Circles ----------
    mc(T2, r"Does the point \((5,1)\) lie inside, on or outside the circle \((x-2)^2+(y+3)^2=25\)?",
       "On the circle", ["Inside the circle", "Outside the circle", "At the centre"],
       r"Substitute: \((5-2)^2+(1+3)^2=9+16=25\), which equals \(r^2\), so the point is on the circle."),
    mc(T2, r"A circle has its centre at the origin and passes through \((5,-12)\). Find its radius.",
       r"\(13\)", [r"\(17\)", r"\(7\)", r"\(169\)"],
       r"\(r=\sqrt{5^2+(-12)^2}=\sqrt{169}=13\)."),
    mc(T2, r"A circle has centre \((3,-4)\) and just touches the \(x\)-axis. Find its radius.",
       r"\(4\)", [r"\(3\)", r"\(5\)", r"\(7\)"],
       r"The centre is 4 units below the \(x\)-axis, so the radius must be 4 for the circle to touch it."),
    mc(T2, r"A diameter of a circle joins \((-1,2)\) and \((7,8)\). Find the equation of the circle.",
       r"\((x-3)^2+(y-5)^2=25\)", [r"\((x-3)^2+(y-5)^2=100\)", r"\((x-4)^2+(y-3)^2=25\)", r"\((x+3)^2+(y+5)^2=25\)"],
       r"Centre is the midpoint \((3,5)\). The diameter is \(\sqrt{8^2+6^2}=10\), so \(r=5\) and \(r^2=25\)."),
    mc(T2, r"The circle \(x^2+y^2=16\) is translated 4 units right and 1 unit down. Write the new equation.",
       r"\((x-4)^2+(y+1)^2=16\)", [r"\((x+4)^2+(y-1)^2=16\)", r"\((x-4)^2+(y-1)^2=16\)", r"\((x-1)^2+(y+4)^2=16\)"],
       r"Right 4 means \(h=4\) and down 1 means \(k=-1\). The radius stays 4."),
    mc(T2, r"State the domain and range of the circle \((x-2)^2+(y+1)^2=9\).",
       r"Domain \(-1\le x\le 5\), range \(-4\le y\le 2\)", [r"Domain \(-4\le x\le 2\), range \(-1\le y\le 5\)", r"Domain \(-7\le x\le 11\), range \(-10\le y\le 8\)", r"Domain \(-3\le x\le 3\), range \(-3\le y\le 3\)"],
       r"Centre \((2,-1)\), radius 3. Go 3 left and right of \(x=2\), and 3 down and up from \(y=-1\)."),
    mc(T2, r"Two circles have centres 10 units apart. Their radii are 3 and 5. How many points do they share?",
       "None", ["One", "Two", "Infinitely many"],
       r"The radii add to \(3+5=8\), which is less than 10, so the circles do not reach each other."),
    op(T2, r"Write the circle \((x-1)^2+(y+3)^2=10\) in general form.",
       r"Expand: \(x^2-2x+1+y^2+6y+9=10\)." "\n"
       r"Collect terms: \(x^2+y^2-2x+6y+10-10=0\)." "\n"
       r"\(x^2+y^2-2x+6y=0\)" "\n"
       r"Watch for: move everything to one side so the right-hand side is 0."),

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
    mc(T3, r"A parabola has focus \((2,0)\) and directrix \(x=-2\). Find its equation.",
       r"\(y^2=8x\)", [r"\(x^2=8y\)", r"\(y^2=2x\)", r"\(y^2=-8x\)"],
       r"The vertex is halfway between focus and directrix, at the origin, so \(p=2\). It opens toward the focus (right): \(y^2=4px=8x\)."),
    mc(T3, r"Find the focus of \((x-4)^2=6(y+1)\).",
       r"\((4,\,0.5)\)", [r"\((4,\,2)\)", r"\((4,\,-2.5)\)", r"\((5.5,\,-1)\)"],
       r"Vertex \((4,-1)\). \(4p=6\), so \(p=1.5\). It opens up, so add 1.5 to the \(y\)-coordinate: \((4,0.5)\)."),
    mc(T3, r"The point \((2,4)\) lies on \(y^2=8x\). How far is it from the focus?",
       r"\(4\)", [r"\(2\)", r"\(\sqrt{20}\)", r"\(6\)"],
       r"The directrix is \(x=-2\), which is 4 units from the point. On a parabola, distance to the focus equals distance to the directrix."),
    op(T3, r"State the vertex, focus and directrix of \((x+2)^2=-8(y-1)\).",
       r"Vertex \((-2,1)\)." "\n"
       r"\(4p=-8\), so \(p=-2\). \(x\) is squared and \(p<0\), so it opens down." "\n"
       r"Focus: 2 units below the vertex, \((-2,-1)\)." "\n"
       r"Directrix: 2 units above the vertex, \(y=3\)." "\n"
       r"Watch for: the focus is inside the curve and the directrix is outside it."),

    # ---------- Ellipses ----------
    mc(T4, r"Find the vertices of the ellipse \(\dfrac{x^2}{25}+\dfrac{y^2}{9}=1\).",
       r"\((\pm 5,0)\)", [r"\((0,\pm 5)\)", r"\((\pm 25,0)\)", r"\((\pm 3,0)\)"],
       r"The larger denominator (25) is under \(x^2\), so the major axis is horizontal and \(a=5\)."),
    mc(T4, r"Find the foci of the ellipse \(\dfrac{x^2}{25}+\dfrac{y^2}{9}=1\).",
       r"\((\pm 4,0)\)", [r"\((\pm\sqrt{34},0)\)", r"\((0,\pm 4)\)", r"\((\pm 3,0)\)"],
       r"For an ellipse \(c^2=a^2-b^2=25-9=16\), so \(c=4\). The foci lie on the major axis."),
    mc(T4, r"Find the length of the major axis of \(\dfrac{x^2}{16}+\dfrac{y^2}{36}=1\).",
       r"\(12\)", [r"\(6\)", r"\(8\)", r"\(36\)"],
       r"The larger denominator is 36, so \(a=6\) and the major axis is \(2a=12\). Watch for: \(a\) is half the axis."),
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
    mc(T4, "An elliptical running track is 100 m long and 60 m wide. With the centre at the origin and the long side along the x-axis, which equation models it?",
       r"\(\dfrac{x^2}{2500}+\dfrac{y^2}{900}=1\)", [r"\(\dfrac{x^2}{10000}+\dfrac{y^2}{3600}=1\)", r"\(\dfrac{x^2}{900}+\dfrac{y^2}{2500}=1\)", r"\(\dfrac{x^2}{100}+\dfrac{y^2}{60}=1\)"],
       r"Halve the length and width: \(a=50,\ b=30\), so \(a^2=2500\) and \(b^2=900\)."),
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
    mc(T5, r"Find the vertices of \(\dfrac{y^2}{25}-\dfrac{x^2}{4}=1\).",
       r"\((0,\pm 5)\)", [r"\((\pm 5,0)\)", r"\((0,\pm 2)\)", r"\((\pm 2,0)\)"],
       r"The positive term is \(y^2\), so the vertices are on the \(y\)-axis, and \(a=\sqrt{25}=5\)."),
    mc(T5, r"Find the eccentricity of \(\dfrac{x^2}{16}-\dfrac{y^2}{9}=1\).",
       r"\(\dfrac{5}{4}\)", [r"\(\dfrac{4}{5}\)", r"\(\dfrac{3}{4}\)", r"\(\dfrac{\sqrt{7}}{4}\)"],
       r"\(c^2=16+9=25\), so \(c=5\) and \(e=\dfrac{c}{a}=\dfrac{5}{4}\)."),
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
    op(T5, "Explain why the eccentricity of a hyperbola is always greater than 1, but the eccentricity of an ellipse is always less than 1.",
       r"Hyperbola: \(c^2=a^2+b^2\), so \(c^2>a^2\) and \(c>a\). That makes \(e=\dfrac{c}{a}>1\)." "\n"
       r"Ellipse: \(c^2=a^2-b^2\), so \(c^2<a^2\) and \(c<a\). That makes \(e=\dfrac{c}{a}<1\)." "\n"
       r"Watch for: the sign in the \(a,\ b,\ c\) relation is what decides it."),

    # ---------- Mean, variance and standard deviation ----------
    mc(T6, "Every value in a data set has 5 added to it. What happens to the mean and the standard deviation?",
       "The mean goes up by 5; the standard deviation stays the same",
       ["Both go up by 5", "The mean stays the same; the standard deviation goes up by 5", "Neither changes"],
       "Adding 5 moves every value along by the same amount, so the centre moves but the spread does not."),
    mc(T6, "What is the standard deviation of the data 8, 8, 8, 8, 8?",
       r"\(0\)", [r"\(8\)", r"\(1\)", r"\(40\)"],
       "Every value equals the mean, so there is no spread at all."),
    mc(T6, r"A data set has variance \(2.25\). What is its standard deviation?",
       r"\(1.5\)", [r"\(5.0625\)", r"\(1.125\)", r"\(0.15\)"],
       r"Standard deviation \(=\sqrt{\text{variance}}=\sqrt{2.25}=1.5\)."),
    mc(T6, "The mean of four numbers is 6. A fifth number, 11, is added. Find the new mean.",
       r"\(7\)", [r"\(8.5\)", r"\(6\)", r"\(6.5\)"],
       r"The four numbers total \(4\times 6=24\). New total \(24+11=35\), and \(\dfrac{35}{5}=7\)."),
    mc(T6, "Which formula gives the population variance?",
       r"\(\dfrac{\sum x^2}{n}-\bar{x}^2\)", [r"\(\dfrac{\sum x^2}{n}-\bar{x}\)", r"\(\left(\dfrac{\sum x}{n}\right)^2-\bar{x}^2\)", r"\(\sqrt{\dfrac{\sum x^2}{n}}-\bar{x}\)"],
       r"\(\sigma^2=\dfrac{\sum x^2}{n}-\bar{x}^2\): the mean of the squares minus the square of the mean."),
    mc(T6, "Class A and Class B have the same mean test score. Class B has a larger standard deviation. What does this tell you?",
       "Class B's scores are more spread out from the mean", ["Class B scored higher on average", "Class B has more students", "Class B's scores are closer together"],
       "Standard deviation measures spread around the mean. It says nothing about the average or the class size."),
    mc(T6, "Why is a mean worked out from grouped data only an estimate?",
       "The exact values are unknown, so each class is represented by its midpoint",
       ["The frequencies are always rounded", "Grouped data has no mean", "The class widths are always different"],
       "We only know how many values fall in each class, not what they are, so the midpoint stands in for every value in that class."),
    op(T6, "A data set has mean 10 and variance 4. Every value is multiplied by 3. Find the new mean, standard deviation and variance.",
       r"New mean: \(3\times 10=30\)." "\n"
       r"Old standard deviation \(=\sqrt{4}=2\), so the new one is \(3\times 2=6\)." "\n"
       r"New variance \(=6^2=36\), which is \(3^2\times 4\)." "\n"
       r"Watch for: multiplying scales the spread, so the variance goes up by the square of the factor."),

    # ---------- Discrete random variables ----------
    mc(T7, r"\(X\) takes the values 1, 2, 3, 4, 5, each with the same probability. Find \(P(X=3)\).",
       r"\(0.2\)", [r"\(0.3\)", r"\(0.6\)", r"\(0.25\)"],
       r"Five equally likely values share a total of 1, so each has probability \(\dfrac{1}{5}=0.2\)."),
    mc(T7, r"\(E(X)=2\) and \(E(X^2)=5\). Find \(\text{Var}(X)\).",
       r"\(1\)", [r"\(3\)", r"\(9\)", r"\(\sqrt{3}\)"],
       r"\(\text{Var}(X)=E(X^2)-[E(X)]^2=5-2^2=1\)."),
    mc(T7, r"A student says \(E(X)=2.5\) for the number of texts she gets in an hour. What does this mean?",
       "Over many hours, she gets 2.5 texts per hour on average",
       ["She gets exactly 2.5 texts every hour", "2.5 texts is the most likely number", "She never gets more than 2.5 texts"],
       r"Expected value is a long-run average. It does not have to be a value \(X\) can actually take."),
    mc(T7, "A game costs $4 to play. You win $20 with probability 0.1, and otherwise win nothing. What is the expected profit per game?",
       "Lose $2", ["Win $2", "Win $16", "Break even"],
       r"Expected winnings \(=20\times 0.1=\$2\). Take off the $4 cost: \(2-4=-\$2\). The game is not fair."),
    mc(T7, "Which of these is a discrete random variable?",
       "The number of goals scored in a match", ["The height of a student", "The time taken to run 100 m", "The mass of an apple"],
       "Discrete variables are counted (0, 1, 2, ...). Height, time and mass are measured, so they are continuous."),
    mc(T7, "Which list of probabilities could make a valid probability distribution?",
       "0.25, 0.4, 0.35", ["0.5, 0.4, 0.3", "0.6, 0.5, −0.1", "0.2, 0.2, 0.2"],
       "Each probability must be between 0 and 1, and they must add to exactly 1."),
    mc(T7, "A game costs $3 to play. The probability of winning is 0.2. What prize makes the game fair?",
       "$15", ["$3", "$0.60", "$12"],
       r"Fair means expected winnings equal the cost: \(0.2\times\text{prize}=3\), so the prize is $15."),
    mc(T7, r"\(X\) takes values 0 and 2, each with probability 0.5. Find \(\text{Var}(X)\).",
       r"\(1\)", [r"\(2\)", r"\(0\)", r"\(4\)"],
       r"\(E(X)=1\), \(E(X^2)=0(0.5)+4(0.5)=2\). \(\text{Var}(X)=E(X^2)-[E(X)]^2=2-1=1\)."),
    op(T7, r"\(X\) takes values 1, 2, 3 with probabilities 0.2, \(a\), \(b\). Given \(E(X)=2.1\), find \(a\) and \(b\).",
       r"Sum to 1: \(0.2+a+b=1\), so \(a+b=0.8\)." "\n"
       r"Expected value: \(0.2+2a+3b=2.1\), so \(2a+3b=1.9\)." "\n"
       r"Double the first: \(2a+2b=1.6\). Subtract: \(b=0.3\), then \(a=0.5\)." "\n"
       r"Watch for: you always get one equation from the total and one from \(E(X)\)."),

    # ---------- Binomial distribution ----------
    mc(T8, "Which of these is one of the conditions for a binomial model?",
       "The probability of success is the same on every trial",
       ["Each trial has at least three possible outcomes", "You keep going until the first success", "Each result depends on the one before"],
       "Binomial needs a fixed number of trials, two outcomes (success or failure), a constant probability, and independent trials."),
    mc(T8, r"\(X\sim B(n,\,p)\) with \(n=48\) and mean \(12\). Find \(p\).",
       r"\(0.25\)", [r"\(4\)", r"\(0.75\)", r"\(0.12\)"],
       r"\(E(X)=np\), so \(48p=12\) and \(p=0.25\)."),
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
