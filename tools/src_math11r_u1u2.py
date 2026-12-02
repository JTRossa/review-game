"""Source for packs/math11r-u1u2-review.js. Maths goes inside \\( ... \\) and is typeset by KaTeX.
   Run: python3 tools/src_math11r_u1u2.py  (writes the pack and the .json upload copy)
   Notation follows the Grade 11 Regular decks: (x-h)^2 = 4p(y-k) parabolas, a^2 = b^2 + c^2 ellipses,
   c^2 = a^2 + b^2 hyperbolas, X ~ B(n, p), X ~ N(mu, sigma^2), 68-95-99.7 rule. The Unit 2 test is
   non-calculator, so the numbers here work without one. No items copied from the unit tests."""
import json, pathlib

T1, T2, T3, T4, T5 = ("Naming the conics", "Circles", "Parabolas", "Ellipses", "Hyperbolas")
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
    mc(T1, "Which conic is a closed, perfectly round curve?",
       "Circle", ["Ellipse", "Parabola", "Hyperbola"],
       "A circle is round, with every point the same distance from the centre."),
    mc(T1, "Which conic has two separate branches?",
       "Hyperbola", ["Parabola", "Ellipse", "Circle"],
       "A hyperbola comes in two pieces that open away from each other."),
    mc(T1, "Which conic is a closed, oval shape?",
       "Ellipse", ["Circle", "Parabola", "Hyperbola"],
       "An ellipse is an oval: a stretched circle."),
    mc(T1, "Which conic is a single U-shaped curve?",
       "Parabola", ["Hyperbola", "Ellipse", "Circle"],
       "A parabola is one U shape. A hyperbola has two."),
    mc(T1, "A flat plane cuts straight across a cone, parallel to the base. Which conic do you get?",
       "Circle", ["Ellipse", "Parabola", "Hyperbola"],
       "A level cut across a cone makes a circle. Tilt the cut a little and you get an ellipse."),
    mc(T1, r"Which conic is \(x^2+y^2=36\)?",
       "Circle", ["Ellipse", "Parabola", "Hyperbola"],
       r"Both \(x^2\) and \(y^2\) are there with the same number in front (1 and 1), so it is a circle."),
    mc(T1, r"Which conic is \(y=x^2+3\)?",
       "Parabola", ["Circle", "Ellipse", "Hyperbola"],
       r"Only \(x\) is squared, so it is a parabola."),
    mc(T1, r"Which conic is \(\dfrac{x^2}{9}+\dfrac{y^2}{4}=1\)?",
       "Ellipse", ["Circle", "Parabola", "Hyperbola"],
       r"A plus sign and different numbers underneath (9 and 4) means an ellipse."),
    mc(T1, r"Which conic is \(\dfrac{x^2}{9}-\dfrac{y^2}{4}=1\)?",
       "Hyperbola", ["Ellipse", "Circle", "Parabola"],
       r"A minus sign between the \(x^2\) and \(y^2\) parts means a hyperbola."),

    # ---------- Circles ----------
    mc(T2, r"Find the centre of the circle \((x-2)^2+(y-6)^2=16\).",
       r"\((2,6)\)", [r"\((-2,-6)\)", r"\((6,2)\)", r"\((2,-6)\)"],
       r"Standard form is \((x-h)^2+(y-k)^2=r^2\). Here \(h=2\) and \(k=6\)."),
    mc(T2, r"Find the radius of the circle \((x-2)^2+(y-6)^2=16\).",
       r"\(4\)", [r"\(16\)", r"\(8\)", r"\(2\)"],
       r"\(r^2=16\), so \(r=4\). Watch for: the number on the right is \(r^2\), not \(r\)."),
    mc(T2, r"Find the centre of the circle \((x+3)^2+(y-1)^2=4\).",
       r"\((-3,1)\)", [r"\((3,-1)\)", r"\((3,1)\)", r"\((-3,-1)\)"],
       r"\(x+3\) is \(x-(-3)\), so \(h=-3\). The sign flips."),
    mc(T2, r"Find the radius of \(x^2+y^2=81\).",
       r"\(9\)", [r"\(81\)", r"\(40.5\)", r"\(3\)"],
       r"\(r^2=81\), so \(r=9\). The centre is the origin."),
    mc(T2, r"Write the equation of the circle with centre \((0,0)\) and radius \(5\).",
       r"\(x^2+y^2=25\)", [r"\(x^2+y^2=5\)", r"\(x^2+y^2=10\)", r"\((x-5)^2+(y-5)^2=25\)"],
       r"\(x^2+y^2=r^2\) and \(5^2=25\)."),
    mc(T2, r"Write the equation of the circle with centre \((1,4)\) and radius \(2\).",
       r"\((x-1)^2+(y-4)^2=4\)", [r"\((x+1)^2+(y+4)^2=4\)", r"\((x-1)^2+(y-4)^2=2\)", r"\((x-4)^2+(y-1)^2=4\)"],
       r"Put \(h=1,\ k=4\) into \((x-h)^2+(y-k)^2=r^2\), and \(r^2=2^2=4\)."),
    mc(T2, "Every point on a circle is the same distance from which point?",
       "The centre", ["The focus", "The vertex", "The origin"],
       "That fixed distance is the radius. The centre is not always the origin."),
    op(T2, r"Write down the centre and radius of \((x-5)^2+(y+2)^2=49\).",
       r"Centre \((5,-2)\)." "\n"
       r"Radius \(\sqrt{49}=7\)." "\n"
       r"Watch for: flip the signs for the centre, and square-root for the radius."),

    # ---------- Parabolas ----------
    mc(T3, r"Which way does \(y=-2x^2\) open?",
       "Down", ["Up", "Left", "Right"],
       r"The number in front of \(x^2\) is negative, so it opens down."),
    mc(T3, r"Which way does \(y^2=4x\) open?",
       "Right", ["Left", "Up", "Down"],
       r"\(y\) is squared, so it opens sideways. The 4 is positive, so it opens right."),
    mc(T3, r"Find the vertex of \(y=(x-3)^2+5\).",
       r"\((3,5)\)", [r"\((-3,5)\)", r"\((3,-5)\)", r"\((5,3)\)"],
       r"\(y=a(x-h)^2+k\) has vertex \((h,k)\). Flip the sign inside the bracket only."),
    mc(T3, r"Find the vertex of \((x+1)^2=8(y-2)\).",
       r"\((-1,2)\)", [r"\((1,-2)\)", r"\((-1,-2)\)", r"\((8,2)\)"],
       r"Form \((x-h)^2=4p(y-k)\): \(h=-1,\ k=2\)."),
    mc(T3, "What is the turning point of a parabola called?",
       "The vertex", ["The focus", "The centre", "The directrix"],
       "The vertex is where the parabola turns around."),
    mc(T3, "A parabola has a fixed point and a fixed line. What are they called?",
       "The focus and the directrix", ["The centre and the radius", "The vertex and the axis", "The foci and the asymptote"],
       "Every point on a parabola is the same distance from the focus (a point) and the directrix (a line)."),
    mc(T3, r"Find the focus of \(x^2=4y\).",
       r"\((0,1)\)", [r"\((0,4)\)", r"\((1,0)\)", r"\((0,-1)\)"],
       r"\(x^2=4py\), so \(4p=4\) and \(p=1\). It opens up, so the focus is 1 above the vertex."),
    op(T3, r"Write the vertex of \(y=(x+4)^2-1\) and say which way it opens.",
       r"Vertex \((-4,-1)\)." "\n"
       r"It opens up, because the number in front of the bracket is positive (1)." "\n"
       r"Watch for: flip the sign inside the bracket, keep the sign outside."),

    # ---------- Ellipses ----------
    mc(T4, r"For \(\dfrac{x^2}{16}+\dfrac{y^2}{9}=1\), find \(a\).",
       r"\(4\)", [r"\(16\)", r"\(3\)", r"\(8\)"],
       r"\(a^2\) is the bigger number, 16, so \(a=4\)."),
    mc(T4, r"For \(\dfrac{x^2}{16}+\dfrac{y^2}{9}=1\), find \(b\).",
       r"\(3\)", [r"\(9\)", r"\(4\)", r"\(4.5\)"],
       r"\(b^2\) is the smaller number, 9, so \(b=3\)."),
    mc(T4, r"Is \(\dfrac{x^2}{16}+\dfrac{y^2}{9}=1\) wide or tall?",
       r"Wide (horizontal)", [r"Tall (vertical)", "It is a circle", "It cannot be told"],
       r"The bigger number, 16, is under \(x^2\), so the ellipse stretches more along the \(x\)-axis."),
    mc(T4, r"Is \(\dfrac{x^2}{4}+\dfrac{y^2}{25}=1\) wide or tall?",
       r"Tall (vertical)", [r"Wide (horizontal)", "It is a circle", "It cannot be told"],
       r"The bigger number, 25, is under \(y^2\), so the ellipse stretches more up and down."),
    mc(T4, r"Find the \(x\)-intercepts of \(\dfrac{x^2}{36}+\dfrac{y^2}{4}=1\).",
       r"\((\pm 6,0)\)", [r"\((\pm 36,0)\)", r"\((\pm 2,0)\)", r"\((0,\pm 6)\)"],
       r"Put \(y=0\): \(x^2=36\), so \(x=\pm 6\)."),
    mc(T4, r"Find the centre of \(\dfrac{(x-1)^2}{9}+\dfrac{(y+2)^2}{4}=1\).",
       r"\((1,-2)\)", [r"\((-1,2)\)", r"\((9,4)\)", r"\((1,2)\)"],
       r"Same rule as a circle: flip the signs inside the brackets."),
    mc(T4, "The longest line across an ellipse, through the centre, is called...",
       "The major axis", ["The minor axis", "The radius", "The directrix"],
       r"The major axis is the long one (length \(2a\)). The minor axis is the short one (length \(2b\))."),
    mc(T4, "An ellipse has two special points inside it. What are they called?",
       "The foci", ["The vertices", "The asymptotes", "The centres"],
       "The two foci sit on the major axis. The sum of the distances to them is the same for every point on the ellipse."),
    op(T4, r"For \(\dfrac{x^2}{25}+\dfrac{y^2}{4}=1\), write down \(a\), \(b\), and the lengths of the major and minor axes.",
       r"\(a^2=25\), so \(a=5\). \(b^2=4\), so \(b=2\)." "\n"
       r"Major axis \(=2a=10\). Minor axis \(=2b=4\)." "\n"
       r"Watch for: square-root first, then double."),

    # ---------- Hyperbolas ----------
    mc(T5, r"Which way does \(\dfrac{x^2}{9}-\dfrac{y^2}{16}=1\) open?",
       "Left and right", ["Up and down", "Up only", "Right only"],
       r"The positive term is \(x^2\), so the branches open left and right."),
    mc(T5, r"Which way does \(\dfrac{y^2}{4}-\dfrac{x^2}{1}=1\) open?",
       "Up and down", ["Left and right", "Down only", "Left only"],
       r"The positive term is \(y^2\), so the branches open up and down."),
    mc(T5, r"Find the vertices of \(\dfrac{x^2}{9}-\dfrac{y^2}{16}=1\).",
       r"\((\pm 3,0)\)", [r"\((\pm 9,0)\)", r"\((0,\pm 4)\)", r"\((\pm 4,0)\)"],
       r"It opens left and right, and \(a^2=9\), so \(a=3\)."),
    mc(T5, r"Find the centre of \(\dfrac{(x-4)^2}{9}-\dfrac{(y-1)^2}{16}=1\).",
       r"\((4,1)\)", [r"\((-4,-1)\)", r"\((9,16)\)", r"\((1,4)\)"],
       r"Flip the signs inside the brackets, just like a circle or ellipse."),
    mc(T5, "The straight lines a hyperbola gets closer and closer to are called...",
       "Asymptotes", ["Directrices", "Axes", "Tangents"],
       "The branches get closer to the asymptotes but never touch them."),
    mc(T5, "What is the difference in the equation between an ellipse and a hyperbola?",
       "An ellipse has a plus sign; a hyperbola has a minus sign",
       ["An ellipse has a minus sign; a hyperbola has a plus sign", "A hyperbola has no squared terms", "An ellipse has only one squared term"],
       r"\(\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1\) is an ellipse. \(\dfrac{x^2}{a^2}-\dfrac{y^2}{b^2}=1\) is a hyperbola."),
    mc(T5, "How many branches does a hyperbola have?",
       r"\(2\)", [r"\(1\)", r"\(4\)", r"\(0\)"],
       "A hyperbola always has two branches that are mirror images."),
    mc(T5, r"For a hyperbola, \(a=3\) and \(b=4\). Use \(c^2=a^2+b^2\) to find \(c\).",
       r"\(5\)", [r"\(7\)", r"\(25\)", r"\(\sqrt{7}\)"],
       r"\(c^2=9+16=25\), so \(c=5\)."),
    op(T5, r"For \(\dfrac{y^2}{16}-\dfrac{x^2}{9}=1\), say which way it opens and write down the vertices.",
       r"The positive term is \(y^2\), so it opens up and down." "\n"
       r"\(a^2=16\), so \(a=4\)." "\n"
       r"Vertices: \((0,4)\) and \((0,-4)\)." "\n"
       r"Watch for: the vertices go on the axis of the positive term."),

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
