/* Box Blast question pack: Grade 11 Regular Maths, Units 1 and 2 review (Conic Sections, Probability Distributions).
   Maths inside \( ... \) is typeset by KaTeX.
   Edit tools/src_math11r_u1u2.py, not this file. No items copied from the unit tests. */
window.BOX_BLAST_PACKS = window.BOX_BLAST_PACKS || [];
window.BOX_BLAST_PACKS.push({
  "id": "math11r-u1u2",
  "subject": "Maths (Grade 11)",
  "title": "Grade 11 Regular Maths: Units 1 and 2 Review",
  "subtitle": "Conic Sections · Probability Distributions",
  "questions": [
    {
      "topic": "Cutting the cone and classifying",
      "q": "A plane cuts one nappe of a double cone at right angles to the axis, and does not pass through the vertex. Which conic is formed?",
      "o": [
        "Circle",
        "Ellipse",
        "Parabola",
        "Hyperbola"
      ],
      "a": 0,
      "e": "A plane perpendicular to the axis cuts a circle. Tilt it a little and the circle becomes an ellipse."
    },
    {
      "topic": "Cutting the cone and classifying",
      "q": "A plane cuts a double cone parallel to the generator (the slanted edge) of the cone. Which conic is formed?",
      "o": [
        "Parabola",
        "Circle",
        "Ellipse",
        "Hyperbola"
      ],
      "a": 0,
      "e": "Parallel to the generator gives a parabola: the curve never closes, and it only cuts one nappe."
    },
    {
      "topic": "Cutting the cone and classifying",
      "q": "A plane cuts a double cone parallel to its axis, so it cuts both nappes. Which conic is formed?",
      "o": [
        "Hyperbola",
        "Parabola",
        "Ellipse",
        "Two parallel lines"
      ],
      "a": 0,
      "e": "Cutting both nappes gives two separate branches, which is a hyperbola."
    },
    {
      "topic": "Cutting the cone and classifying",
      "q": "A plane passes through the vertex of a double cone and is parallel to the axis. What degenerate conic is formed?",
      "o": [
        "Two intersecting lines",
        "A single point",
        "A single line",
        "Two parallel lines"
      ],
      "a": 0,
      "e": "This is the degenerate hyperbola: the two branches shrink down to two lines crossing at the vertex."
    },
    {
      "topic": "Cutting the cone and classifying",
      "q": "What is the eccentricity of every circle?",
      "o": [
        "\\(0\\)",
        "\\(1\\)",
        "Between 0 and 1",
        "Greater than 1"
      ],
      "a": 0,
      "e": "For a circle the foci meet at the centre, so \\(c=0\\) and \\(e=\\dfrac{c}{a}=0\\)."
    },
    {
      "topic": "Cutting the cone and classifying",
      "q": "What is the eccentricity of every parabola?",
      "o": [
        "\\(1\\)",
        "\\(0\\)",
        "Between 0 and 1",
        "Greater than 1"
      ],
      "a": 0,
      "e": "Every point on a parabola is the same distance from the focus and the directrix, so the eccentricity is exactly 1."
    },
    {
      "topic": "Cutting the cone and classifying",
      "q": "A horizontal plane passes through the vertex of a double cone. What degenerate conic is formed?",
      "o": [
        "A single point",
        "Two intersecting lines",
        "A single line",
        "A circle"
      ],
      "a": 0,
      "e": "This is the degenerate circle: the plane only touches the cone at the vertex."
    },
    {
      "topic": "Cutting the cone and classifying",
      "q": "An ellipse has eccentricity close to 0. What does it look like?",
      "o": [
        "Almost a circle",
        "Long and thin",
        "Almost a parabola",
        "Two branches"
      ],
      "a": 0,
      "e": "\\(e=\\dfrac{c}{a}\\). When \\(e\\) is near 0 the foci are close to the centre, so the ellipse is nearly round."
    },
    {
      "topic": "Cutting the cone and classifying",
      "q": "In general form \\(Ax^2+Cy^2+Dx+Ey+F=0\\), which condition tells you the conic is a hyperbola?",
      "o": [
        "\\(A\\) and \\(C\\) have opposite signs",
        "\\(A=C\\)",
        "\\(A\\) and \\(C\\) have the same sign but \\(A\\ne C\\)",
        "\\(A=0\\) or \\(C=0\\)"
      ],
      "a": 0,
      "e": "Opposite signs means hyperbola. \\(A=C\\) is a circle, same sign is an ellipse, and one of them zero is a parabola."
    },
    {
      "topic": "Circles",
      "q": "Does the point \\((5,1)\\) lie inside, on or outside the circle \\((x-2)^2+(y+3)^2=25\\)?",
      "o": [
        "On the circle",
        "Inside the circle",
        "Outside the circle",
        "At the centre"
      ],
      "a": 0,
      "e": "Substitute: \\((5-2)^2+(1+3)^2=9+16=25\\), which equals \\(r^2\\), so the point is on the circle."
    },
    {
      "topic": "Circles",
      "q": "A circle has its centre at the origin and passes through \\((5,-12)\\). Find its radius.",
      "o": [
        "\\(13\\)",
        "\\(17\\)",
        "\\(7\\)",
        "\\(169\\)"
      ],
      "a": 0,
      "e": "\\(r=\\sqrt{5^2+(-12)^2}=\\sqrt{169}=13\\)."
    },
    {
      "topic": "Circles",
      "q": "A circle has centre \\((3,-4)\\) and just touches the \\(x\\)-axis. Find its radius.",
      "o": [
        "\\(4\\)",
        "\\(3\\)",
        "\\(5\\)",
        "\\(7\\)"
      ],
      "a": 0,
      "e": "The centre is 4 units below the \\(x\\)-axis, so the radius must be 4 for the circle to touch it."
    },
    {
      "topic": "Circles",
      "q": "A diameter of a circle joins \\((-1,2)\\) and \\((7,8)\\). Find the equation of the circle.",
      "o": [
        "\\((x-3)^2+(y-5)^2=25\\)",
        "\\((x-3)^2+(y-5)^2=100\\)",
        "\\((x-4)^2+(y-3)^2=25\\)",
        "\\((x+3)^2+(y+5)^2=25\\)"
      ],
      "a": 0,
      "e": "Centre is the midpoint \\((3,5)\\). The diameter is \\(\\sqrt{8^2+6^2}=10\\), so \\(r=5\\) and \\(r^2=25\\)."
    },
    {
      "topic": "Circles",
      "q": "The circle \\(x^2+y^2=16\\) is translated 4 units right and 1 unit down. Write the new equation.",
      "o": [
        "\\((x-4)^2+(y+1)^2=16\\)",
        "\\((x+4)^2+(y-1)^2=16\\)",
        "\\((x-4)^2+(y-1)^2=16\\)",
        "\\((x-1)^2+(y+4)^2=16\\)"
      ],
      "a": 0,
      "e": "Right 4 means \\(h=4\\) and down 1 means \\(k=-1\\). The radius stays 4."
    },
    {
      "topic": "Circles",
      "q": "State the domain and range of the circle \\((x-2)^2+(y+1)^2=9\\).",
      "o": [
        "Domain \\(-1\\le x\\le 5\\), range \\(-4\\le y\\le 2\\)",
        "Domain \\(-4\\le x\\le 2\\), range \\(-1\\le y\\le 5\\)",
        "Domain \\(-7\\le x\\le 11\\), range \\(-10\\le y\\le 8\\)",
        "Domain \\(-3\\le x\\le 3\\), range \\(-3\\le y\\le 3\\)"
      ],
      "a": 0,
      "e": "Centre \\((2,-1)\\), radius 3. Go 3 left and right of \\(x=2\\), and 3 down and up from \\(y=-1\\)."
    },
    {
      "topic": "Circles",
      "q": "Two circles have centres 10 units apart. Their radii are 3 and 5. How many points do they share?",
      "o": [
        "None",
        "One",
        "Two",
        "Infinitely many"
      ],
      "a": 0,
      "e": "The radii add to \\(3+5=8\\), which is less than 10, so the circles do not reach each other."
    },
    {
      "topic": "Circles",
      "type": "open",
      "q": "Write the circle \\((x-1)^2+(y+3)^2=10\\) in general form.",
      "model": "Expand: \\(x^2-2x+1+y^2+6y+9=10\\).\nCollect terms: \\(x^2+y^2-2x+6y+10-10=0\\).\n\\(x^2+y^2-2x+6y=0\\)\nWatch for: move everything to one side so the right-hand side is 0."
    },
    {
      "topic": "Parabolas",
      "q": "Find the vertex and the direction of opening of \\((y-2)^2=-12(x+1)\\).",
      "o": [
        "Vertex \\((-1,2)\\), opens left",
        "Vertex \\((1,-2)\\), opens left",
        "Vertex \\((-1,2)\\), opens down",
        "Vertex \\((2,-1)\\), opens right"
      ],
      "a": 0,
      "e": "Form \\((y-k)^2=4p(x-h)\\) with \\(h=-1,\\ k=2\\). \\(y\\) is squared, so it opens sideways, and \\(4p=-12<0\\) means left."
    },
    {
      "topic": "Parabolas",
      "q": "Find the focus of the parabola \\(x^2=8y\\).",
      "o": [
        "\\((0,2)\\)",
        "\\((0,8)\\)",
        "\\((2,0)\\)",
        "\\((0,-2)\\)"
      ],
      "a": 0,
      "e": "\\(4p=8\\), so \\(p=2\\). It opens up, so the focus is 2 units above the vertex: \\((0,2)\\)."
    },
    {
      "topic": "Parabolas",
      "q": "Find the directrix of the parabola \\(y^2=20x\\).",
      "o": [
        "\\(x=-5\\)",
        "\\(x=5\\)",
        "\\(y=-5\\)",
        "\\(x=-20\\)"
      ],
      "a": 0,
      "e": "\\(4p=20\\), so \\(p=5\\). It opens right, so the directrix is the vertical line 5 units to the left: \\(x=-5\\)."
    },
    {
      "topic": "Parabolas",
      "q": "A parabola has its vertex at the origin and focus \\((0,-3)\\). Find its equation.",
      "o": [
        "\\(x^2=-12y\\)",
        "\\(y^2=-12x\\)",
        "\\(x^2=-3y\\)",
        "\\(x^2=12y\\)"
      ],
      "a": 0,
      "e": "The focus is below the vertex, so it opens down and \\(p=-3\\). \\(x^2=4py=-12y\\)."
    },
    {
      "topic": "Parabolas",
      "q": "A parabola has focus \\((2,0)\\) and directrix \\(x=-2\\). Find its equation.",
      "o": [
        "\\(y^2=8x\\)",
        "\\(x^2=8y\\)",
        "\\(y^2=2x\\)",
        "\\(y^2=-8x\\)"
      ],
      "a": 0,
      "e": "The vertex is halfway between focus and directrix, at the origin, so \\(p=2\\). It opens toward the focus (right): \\(y^2=4px=8x\\)."
    },
    {
      "topic": "Parabolas",
      "q": "Find the focus of \\((x-4)^2=6(y+1)\\).",
      "o": [
        "\\((4,\\,0.5)\\)",
        "\\((4,\\,2)\\)",
        "\\((4,\\,-2.5)\\)",
        "\\((5.5,\\,-1)\\)"
      ],
      "a": 0,
      "e": "Vertex \\((4,-1)\\). \\(4p=6\\), so \\(p=1.5\\). It opens up, so add 1.5 to the \\(y\\)-coordinate: \\((4,0.5)\\)."
    },
    {
      "topic": "Parabolas",
      "q": "The point \\((2,4)\\) lies on \\(y^2=8x\\). How far is it from the focus?",
      "o": [
        "\\(4\\)",
        "\\(2\\)",
        "\\(\\sqrt{20}\\)",
        "\\(6\\)"
      ],
      "a": 0,
      "e": "The directrix is \\(x=-2\\), which is 4 units from the point. On a parabola, distance to the focus equals distance to the directrix."
    },
    {
      "topic": "Parabolas",
      "type": "open",
      "q": "State the vertex, focus and directrix of \\((x+2)^2=-8(y-1)\\).",
      "model": "Vertex \\((-2,1)\\).\n\\(4p=-8\\), so \\(p=-2\\). \\(x\\) is squared and \\(p<0\\), so it opens down.\nFocus: 2 units below the vertex, \\((-2,-1)\\).\nDirectrix: 2 units above the vertex, \\(y=3\\).\nWatch for: the focus is inside the curve and the directrix is outside it."
    },
    {
      "topic": "Ellipses",
      "q": "Find the vertices of the ellipse \\(\\dfrac{x^2}{25}+\\dfrac{y^2}{9}=1\\).",
      "o": [
        "\\((\\pm 5,0)\\)",
        "\\((0,\\pm 5)\\)",
        "\\((\\pm 25,0)\\)",
        "\\((\\pm 3,0)\\)"
      ],
      "a": 0,
      "e": "The larger denominator (25) is under \\(x^2\\), so the major axis is horizontal and \\(a=5\\)."
    },
    {
      "topic": "Ellipses",
      "q": "Find the foci of the ellipse \\(\\dfrac{x^2}{25}+\\dfrac{y^2}{9}=1\\).",
      "o": [
        "\\((\\pm 4,0)\\)",
        "\\((\\pm\\sqrt{34},0)\\)",
        "\\((0,\\pm 4)\\)",
        "\\((\\pm 3,0)\\)"
      ],
      "a": 0,
      "e": "For an ellipse \\(c^2=a^2-b^2=25-9=16\\), so \\(c=4\\). The foci lie on the major axis."
    },
    {
      "topic": "Ellipses",
      "q": "Find the length of the major axis of \\(\\dfrac{x^2}{16}+\\dfrac{y^2}{36}=1\\).",
      "o": [
        "\\(12\\)",
        "\\(6\\)",
        "\\(8\\)",
        "\\(36\\)"
      ],
      "a": 0,
      "e": "The larger denominator is 36, so \\(a=6\\) and the major axis is \\(2a=12\\). Watch for: \\(a\\) is half the axis."
    },
    {
      "topic": "Ellipses",
      "q": "Find the centre of \\(\\dfrac{(x+1)^2}{9}+\\dfrac{(y-4)^2}{4}=1\\).",
      "o": [
        "\\((-1,4)\\)",
        "\\((1,-4)\\)",
        "\\((-1,-4)\\)",
        "\\((9,4)\\)"
      ],
      "a": 0,
      "e": "Read \\(h\\) and \\(k\\) from \\((x-h)\\) and \\((y-k)\\): \\(h=-1,\\ k=4\\)."
    },
    {
      "topic": "Ellipses",
      "q": "An ellipse has centre at the origin, a vertical major axis of length 14, and a minor axis of length 8. Find its equation.",
      "o": [
        "\\(\\dfrac{x^2}{16}+\\dfrac{y^2}{49}=1\\)",
        "\\(\\dfrac{x^2}{49}+\\dfrac{y^2}{16}=1\\)",
        "\\(\\dfrac{x^2}{64}+\\dfrac{y^2}{196}=1\\)",
        "\\(\\dfrac{x^2}{8}+\\dfrac{y^2}{14}=1\\)"
      ],
      "a": 0,
      "e": "Halve the lengths: \\(a=7,\\ b=4\\). Vertical major axis, so \\(a^2=49\\) goes under \\(y^2\\)."
    },
    {
      "topic": "Ellipses",
      "q": "Which relation connects \\(a\\), \\(b\\) and \\(c\\) for an ellipse?",
      "o": [
        "\\(a^2=b^2+c^2\\)",
        "\\(c^2=a^2+b^2\\)",
        "\\(b^2=a^2+c^2\\)",
        "\\(a=b+c\\)"
      ],
      "a": 0,
      "e": "For an ellipse \\(a\\) is the biggest, so \\(a^2=b^2+c^2\\). Watch for: \\(c^2=a^2+b^2\\) is the hyperbola."
    },
    {
      "topic": "Ellipses",
      "q": "Find the eccentricity of \\(\\dfrac{x^2}{100}+\\dfrac{y^2}{36}=1\\).",
      "o": [
        "\\(0.8\\)",
        "\\(0.6\\)",
        "\\(1.25\\)",
        "\\(\\dfrac{36}{100}\\)"
      ],
      "a": 0,
      "e": "\\(c^2=100-36=64\\), so \\(c=8\\) and \\(e=\\dfrac{c}{a}=\\dfrac{8}{10}=0.8\\). An ellipse always has \\(0<e<1\\)."
    },
    {
      "topic": "Ellipses",
      "q": "An elliptical running track is 100 m long and 60 m wide. With the centre at the origin and the long side along the x-axis, which equation models it?",
      "o": [
        "\\(\\dfrac{x^2}{2500}+\\dfrac{y^2}{900}=1\\)",
        "\\(\\dfrac{x^2}{10000}+\\dfrac{y^2}{3600}=1\\)",
        "\\(\\dfrac{x^2}{900}+\\dfrac{y^2}{2500}=1\\)",
        "\\(\\dfrac{x^2}{100}+\\dfrac{y^2}{60}=1\\)"
      ],
      "a": 0,
      "e": "Halve the length and width: \\(a=50,\\ b=30\\), so \\(a^2=2500\\) and \\(b^2=900\\)."
    },
    {
      "topic": "Ellipses",
      "type": "open",
      "q": "Write \\(16x^2+25y^2=400\\) in standard form. Then state the vertices and the foci.",
      "model": "Divide by 400: \\(\\dfrac{x^2}{25}+\\dfrac{y^2}{16}=1\\).\n\\(a=5,\\ b=4\\), major axis horizontal, so the vertices are \\((\\pm 5,0)\\).\n\\(c^2=25-16=9\\), so \\(c=3\\) and the foci are \\((\\pm 3,0)\\).\nWatch for: the right-hand side must be 1 before you read off \\(a\\) and \\(b\\)."
    },
    {
      "topic": "Hyperbolas",
      "q": "Find the vertices of the hyperbola \\(\\dfrac{x^2}{16}-\\dfrac{y^2}{9}=1\\).",
      "o": [
        "\\((\\pm 4,0)\\)",
        "\\((0,\\pm 3)\\)",
        "\\((\\pm 5,0)\\)",
        "\\((\\pm 16,0)\\)"
      ],
      "a": 0,
      "e": "The positive term is \\(x^2\\), so it opens left and right, and \\(a=4\\)."
    },
    {
      "topic": "Hyperbolas",
      "q": "Find the foci of \\(\\dfrac{x^2}{16}-\\dfrac{y^2}{9}=1\\).",
      "o": [
        "\\((\\pm 5,0)\\)",
        "\\((\\pm\\sqrt{7},0)\\)",
        "\\((0,\\pm 5)\\)",
        "\\((\\pm 4,0)\\)"
      ],
      "a": 0,
      "e": "For a hyperbola \\(c^2=a^2+b^2=16+9=25\\), so \\(c=5\\)."
    },
    {
      "topic": "Hyperbolas",
      "q": "Find the asymptotes of \\(\\dfrac{x^2}{16}-\\dfrac{y^2}{9}=1\\).",
      "o": [
        "\\(y=\\pm\\dfrac{3}{4}x\\)",
        "\\(y=\\pm\\dfrac{4}{3}x\\)",
        "\\(y=\\pm\\dfrac{9}{16}x\\)",
        "\\(y=\\pm 3x\\)"
      ],
      "a": 0,
      "e": "For \\(\\dfrac{x^2}{a^2}-\\dfrac{y^2}{b^2}=1\\) the asymptotes are \\(y=\\pm\\dfrac{b}{a}x\\), the diagonals of the central rectangle."
    },
    {
      "topic": "Hyperbolas",
      "q": "Find the vertices of \\(\\dfrac{y^2}{25}-\\dfrac{x^2}{4}=1\\).",
      "o": [
        "\\((0,\\pm 5)\\)",
        "\\((\\pm 5,0)\\)",
        "\\((0,\\pm 2)\\)",
        "\\((\\pm 2,0)\\)"
      ],
      "a": 0,
      "e": "The positive term is \\(y^2\\), so the vertices are on the \\(y\\)-axis, and \\(a=\\sqrt{25}=5\\)."
    },
    {
      "topic": "Hyperbolas",
      "q": "Find the eccentricity of \\(\\dfrac{x^2}{16}-\\dfrac{y^2}{9}=1\\).",
      "o": [
        "\\(\\dfrac{5}{4}\\)",
        "\\(\\dfrac{4}{5}\\)",
        "\\(\\dfrac{3}{4}\\)",
        "\\(\\dfrac{\\sqrt{7}}{4}\\)"
      ],
      "a": 0,
      "e": "\\(c^2=16+9=25\\), so \\(c=5\\) and \\(e=\\dfrac{c}{a}=\\dfrac{5}{4}\\)."
    },
    {
      "topic": "Hyperbolas",
      "q": "Find the centre and vertices of \\(\\dfrac{(x-2)^2}{9}-\\dfrac{(y+1)^2}{16}=1\\).",
      "o": [
        "Centre \\((2,-1)\\), vertices \\((5,-1)\\) and \\((-1,-1)\\)",
        "Centre \\((2,-1)\\), vertices \\((2,3)\\) and \\((2,-5)\\)",
        "Centre \\((-2,1)\\), vertices \\((1,1)\\) and \\((-5,1)\\)",
        "Centre \\((2,-1)\\), vertices \\((11,-1)\\) and \\((-7,-1)\\)"
      ],
      "a": 0,
      "e": "\\(a=3\\) and the \\(x\\) term is positive, so move 3 left and right from \\((2,-1)\\)."
    },
    {
      "topic": "Hyperbolas",
      "q": "Which statement is the definition of a hyperbola?",
      "o": [
        "The difference of the distances from any point to the two foci is constant",
        "The sum of the distances from any point to the two foci is constant",
        "Every point is the same distance from the focus and the directrix",
        "Every point is the same distance from the centre"
      ],
      "a": 0,
      "e": "Difference is constant (equal to \\(2a\\)) for a hyperbola. The sum is an ellipse, focus and directrix is a parabola, and same distance from the centre is a circle."
    },
    {
      "topic": "Hyperbolas",
      "q": "Two listening stations are 26 km apart. A sound reaches one station later, showing the source is 10 km farther from it than from the other station. With the stations on the x-axis and the centre at the origin, which hyperbola does the source lie on?",
      "o": [
        "\\(\\dfrac{x^2}{25}-\\dfrac{y^2}{144}=1\\)",
        "\\(\\dfrac{x^2}{100}-\\dfrac{y^2}{576}=1\\)",
        "\\(\\dfrac{x^2}{169}-\\dfrac{y^2}{25}=1\\)",
        "\\(\\dfrac{x^2}{25}+\\dfrac{y^2}{144}=1\\)"
      ],
      "a": 0,
      "e": "The difference of distances is \\(2a=10\\), so \\(a=5\\). The stations are the foci, so \\(2c=26\\) and \\(c=13\\). \\(b^2=169-25=144\\)."
    },
    {
      "topic": "Hyperbolas",
      "type": "open",
      "q": "Explain why the eccentricity of a hyperbola is always greater than 1, but the eccentricity of an ellipse is always less than 1.",
      "model": "Hyperbola: \\(c^2=a^2+b^2\\), so \\(c^2>a^2\\) and \\(c>a\\). That makes \\(e=\\dfrac{c}{a}>1\\).\nEllipse: \\(c^2=a^2-b^2\\), so \\(c^2<a^2\\) and \\(c<a\\). That makes \\(e=\\dfrac{c}{a}<1\\).\nWatch for: the sign in the \\(a,\\ b,\\ c\\) relation is what decides it."
    },
    {
      "topic": "Mean, variance and standard deviation",
      "q": "Every value in a data set has 5 added to it. What happens to the mean and the standard deviation?",
      "o": [
        "The mean goes up by 5; the standard deviation stays the same",
        "Both go up by 5",
        "The mean stays the same; the standard deviation goes up by 5",
        "Neither changes"
      ],
      "a": 0,
      "e": "Adding 5 moves every value along by the same amount, so the centre moves but the spread does not."
    },
    {
      "topic": "Mean, variance and standard deviation",
      "q": "What is the standard deviation of the data 8, 8, 8, 8, 8?",
      "o": [
        "\\(0\\)",
        "\\(8\\)",
        "\\(1\\)",
        "\\(40\\)"
      ],
      "a": 0,
      "e": "Every value equals the mean, so there is no spread at all."
    },
    {
      "topic": "Mean, variance and standard deviation",
      "q": "A data set has variance \\(2.25\\). What is its standard deviation?",
      "o": [
        "\\(1.5\\)",
        "\\(5.0625\\)",
        "\\(1.125\\)",
        "\\(0.15\\)"
      ],
      "a": 0,
      "e": "Standard deviation \\(=\\sqrt{\\text{variance}}=\\sqrt{2.25}=1.5\\)."
    },
    {
      "topic": "Mean, variance and standard deviation",
      "q": "The mean of four numbers is 6. A fifth number, 11, is added. Find the new mean.",
      "o": [
        "\\(7\\)",
        "\\(8.5\\)",
        "\\(6\\)",
        "\\(6.5\\)"
      ],
      "a": 0,
      "e": "The four numbers total \\(4\\times 6=24\\). New total \\(24+11=35\\), and \\(\\dfrac{35}{5}=7\\)."
    },
    {
      "topic": "Mean, variance and standard deviation",
      "q": "Which formula gives the population variance?",
      "o": [
        "\\(\\dfrac{\\sum x^2}{n}-\\bar{x}^2\\)",
        "\\(\\dfrac{\\sum x^2}{n}-\\bar{x}\\)",
        "\\(\\left(\\dfrac{\\sum x}{n}\\right)^2-\\bar{x}^2\\)",
        "\\(\\sqrt{\\dfrac{\\sum x^2}{n}}-\\bar{x}\\)"
      ],
      "a": 0,
      "e": "\\(\\sigma^2=\\dfrac{\\sum x^2}{n}-\\bar{x}^2\\): the mean of the squares minus the square of the mean."
    },
    {
      "topic": "Mean, variance and standard deviation",
      "q": "Class A and Class B have the same mean test score. Class B has a larger standard deviation. What does this tell you?",
      "o": [
        "Class B's scores are more spread out from the mean",
        "Class B scored higher on average",
        "Class B has more students",
        "Class B's scores are closer together"
      ],
      "a": 0,
      "e": "Standard deviation measures spread around the mean. It says nothing about the average or the class size."
    },
    {
      "topic": "Mean, variance and standard deviation",
      "q": "Why is a mean worked out from grouped data only an estimate?",
      "o": [
        "The exact values are unknown, so each class is represented by its midpoint",
        "The frequencies are always rounded",
        "Grouped data has no mean",
        "The class widths are always different"
      ],
      "a": 0,
      "e": "We only know how many values fall in each class, not what they are, so the midpoint stands in for every value in that class."
    },
    {
      "topic": "Mean, variance and standard deviation",
      "type": "open",
      "q": "A data set has mean 10 and variance 4. Every value is multiplied by 3. Find the new mean, standard deviation and variance.",
      "model": "New mean: \\(3\\times 10=30\\).\nOld standard deviation \\(=\\sqrt{4}=2\\), so the new one is \\(3\\times 2=6\\).\nNew variance \\(=6^2=36\\), which is \\(3^2\\times 4\\).\nWatch for: multiplying scales the spread, so the variance goes up by the square of the factor."
    },
    {
      "topic": "Discrete random variables",
      "q": "\\(X\\) takes the values 1, 2, 3, 4, 5, each with the same probability. Find \\(P(X=3)\\).",
      "o": [
        "\\(0.2\\)",
        "\\(0.3\\)",
        "\\(0.6\\)",
        "\\(0.25\\)"
      ],
      "a": 0,
      "e": "Five equally likely values share a total of 1, so each has probability \\(\\dfrac{1}{5}=0.2\\)."
    },
    {
      "topic": "Discrete random variables",
      "q": "\\(E(X)=2\\) and \\(E(X^2)=5\\). Find \\(\\text{Var}(X)\\).",
      "o": [
        "\\(1\\)",
        "\\(3\\)",
        "\\(9\\)",
        "\\(\\sqrt{3}\\)"
      ],
      "a": 0,
      "e": "\\(\\text{Var}(X)=E(X^2)-[E(X)]^2=5-2^2=1\\)."
    },
    {
      "topic": "Discrete random variables",
      "q": "A student says \\(E(X)=2.5\\) for the number of texts she gets in an hour. What does this mean?",
      "o": [
        "Over many hours, she gets 2.5 texts per hour on average",
        "She gets exactly 2.5 texts every hour",
        "2.5 texts is the most likely number",
        "She never gets more than 2.5 texts"
      ],
      "a": 0,
      "e": "Expected value is a long-run average. It does not have to be a value \\(X\\) can actually take."
    },
    {
      "topic": "Discrete random variables",
      "q": "A game costs $4 to play. You win $20 with probability 0.1, and otherwise win nothing. What is the expected profit per game?",
      "o": [
        "Lose $2",
        "Win $2",
        "Win $16",
        "Break even"
      ],
      "a": 0,
      "e": "Expected winnings \\(=20\\times 0.1=\\$2\\). Take off the $4 cost: \\(2-4=-\\$2\\). The game is not fair."
    },
    {
      "topic": "Discrete random variables",
      "q": "Which of these is a discrete random variable?",
      "o": [
        "The number of goals scored in a match",
        "The height of a student",
        "The time taken to run 100 m",
        "The mass of an apple"
      ],
      "a": 0,
      "e": "Discrete variables are counted (0, 1, 2, ...). Height, time and mass are measured, so they are continuous."
    },
    {
      "topic": "Discrete random variables",
      "q": "Which list of probabilities could make a valid probability distribution?",
      "o": [
        "0.25, 0.4, 0.35",
        "0.5, 0.4, 0.3",
        "0.6, 0.5, −0.1",
        "0.2, 0.2, 0.2"
      ],
      "a": 0,
      "e": "Each probability must be between 0 and 1, and they must add to exactly 1."
    },
    {
      "topic": "Discrete random variables",
      "q": "A game costs $3 to play. The probability of winning is 0.2. What prize makes the game fair?",
      "o": [
        "$15",
        "$3",
        "$0.60",
        "$12"
      ],
      "a": 0,
      "e": "Fair means expected winnings equal the cost: \\(0.2\\times\\text{prize}=3\\), so the prize is $15."
    },
    {
      "topic": "Discrete random variables",
      "q": "\\(X\\) takes values 0 and 2, each with probability 0.5. Find \\(\\text{Var}(X)\\).",
      "o": [
        "\\(1\\)",
        "\\(2\\)",
        "\\(0\\)",
        "\\(4\\)"
      ],
      "a": 0,
      "e": "\\(E(X)=1\\), \\(E(X^2)=0(0.5)+4(0.5)=2\\). \\(\\text{Var}(X)=E(X^2)-[E(X)]^2=2-1=1\\)."
    },
    {
      "topic": "Discrete random variables",
      "type": "open",
      "q": "\\(X\\) takes values 1, 2, 3 with probabilities 0.2, \\(a\\), \\(b\\). Given \\(E(X)=2.1\\), find \\(a\\) and \\(b\\).",
      "model": "Sum to 1: \\(0.2+a+b=1\\), so \\(a+b=0.8\\).\nExpected value: \\(0.2+2a+3b=2.1\\), so \\(2a+3b=1.9\\).\nDouble the first: \\(2a+2b=1.6\\). Subtract: \\(b=0.3\\), then \\(a=0.5\\).\nWatch for: you always get one equation from the total and one from \\(E(X)\\)."
    },
    {
      "topic": "Binomial distribution",
      "q": "Which of these is one of the conditions for a binomial model?",
      "o": [
        "The probability of success is the same on every trial",
        "Each trial has at least three possible outcomes",
        "You keep going until the first success",
        "Each result depends on the one before"
      ],
      "a": 0,
      "e": "Binomial needs a fixed number of trials, two outcomes (success or failure), a constant probability, and independent trials."
    },
    {
      "topic": "Binomial distribution",
      "q": "\\(X\\sim B(n,\\,p)\\) with \\(n=48\\) and mean \\(12\\). Find \\(p\\).",
      "o": [
        "\\(0.25\\)",
        "\\(4\\)",
        "\\(0.75\\)",
        "\\(0.12\\)"
      ],
      "a": 0,
      "e": "\\(E(X)=np\\), so \\(48p=12\\) and \\(p=0.25\\)."
    },
    {
      "topic": "Binomial distribution",
      "q": "\\(X\\sim B(4,\\,0.5)\\). Find \\(P(X=2)\\).",
      "o": [
        "\\(\\dfrac{3}{8}\\)",
        "\\(\\dfrac{1}{4}\\)",
        "\\(\\dfrac{1}{2}\\)",
        "\\(\\dfrac{1}{16}\\)"
      ],
      "a": 0,
      "e": "\\(\\binom{4}{2}(0.5)^2(0.5)^2=6\\times\\dfrac{1}{16}=\\dfrac{3}{8}\\)."
    },
    {
      "topic": "Binomial distribution",
      "q": "\\(X\\sim B(3,\\,0.2)\\). Find \\(P(X=0)\\).",
      "o": [
        "\\(0.512\\)",
        "\\(0.008\\)",
        "\\(0\\)",
        "\\(0.8\\)"
      ],
      "a": 0,
      "e": "\\(P(X=0)=(0.8)^3=0.512\\). No successes means every trial is a failure."
    },
    {
      "topic": "Binomial distribution",
      "q": "\\(X\\sim B(40,\\,0.25)\\). Find the mean of \\(X\\).",
      "o": [
        "\\(10\\)",
        "\\(7.5\\)",
        "\\(40.25\\)",
        "\\(160\\)"
      ],
      "a": 0,
      "e": "\\(E(X)=np=40\\times 0.25=10\\)."
    },
    {
      "topic": "Binomial distribution",
      "q": "\\(X\\sim B(50,\\,0.2)\\). Find the variance of \\(X\\).",
      "o": [
        "\\(8\\)",
        "\\(10\\)",
        "\\(\\sqrt{8}\\)",
        "\\(2\\)"
      ],
      "a": 0,
      "e": "\\(\\text{Var}(X)=np(1-p)=50\\times 0.2\\times 0.8=8\\). Watch for: the standard deviation would be \\(\\sqrt{8}\\)."
    },
    {
      "topic": "Binomial distribution",
      "q": "A fair coin is tossed 3 times. Find the probability of at least one head.",
      "o": [
        "\\(\\dfrac{7}{8}\\)",
        "\\(\\dfrac{1}{8}\\)",
        "\\(\\dfrac{3}{8}\\)",
        "\\(\\dfrac{1}{2}\\)"
      ],
      "a": 0,
      "e": "\\(P(X\\ge 1)=1-P(X=0)=1-\\left(\\dfrac{1}{2}\\right)^3=\\dfrac{7}{8}\\)."
    },
    {
      "topic": "Binomial distribution",
      "q": "Your calculator's Binomial CD gives \\(P(X\\le x)\\). Which expression equals \\(P(X>3)\\)?",
      "o": [
        "\\(1-P(X\\le 3)\\)",
        "\\(1-P(X\\le 4)\\)",
        "\\(P(X\\le 3)\\)",
        "\\(1-P(X\\le 2)\\)"
      ],
      "a": 0,
      "e": "\\(X>3\\) means 4 or more, so take away everything up to and including 3."
    },
    {
      "topic": "Binomial distribution",
      "q": "Which calculator function finds \\(P(X=6)\\) for \\(X\\sim B(15,\\,0.4)\\)?",
      "o": [
        "Binomial PD",
        "Binomial CD",
        "Normal CD",
        "Inverse Normal"
      ],
      "a": 0,
      "e": "PD gives the probability of one exact value. CD gives the cumulative probability up to a value."
    },
    {
      "topic": "Binomial distribution",
      "type": "open",
      "q": "\\(X\\sim B(5,\\,0.4)\\). Find \\(P(X=2)\\) without the distribution function on your calculator.",
      "model": "\\(P(X=2)=\\binom{5}{2}(0.4)^2(0.6)^3\\)\n\\(=10\\times 0.16\\times 0.216\\)\n\\(=0.3456\\)\nWatch for: the powers add to \\(n\\) (here \\(2+3=5\\))."
    },
    {
      "topic": "Normal distribution",
      "q": "In a normal distribution, roughly what percentage of the data lies within one standard deviation of the mean?",
      "o": [
        "68%",
        "95%",
        "99.7%",
        "50%"
      ],
      "a": 0,
      "e": "The 68-95-99.7 rule: about 68% within 1 SD, 95% within 2 SD, and 99.7% within 3 SD."
    },
    {
      "topic": "Normal distribution",
      "q": "\\(X\\sim N(50,\\,16)\\). What is the standard deviation of \\(X\\)?",
      "o": [
        "\\(4\\)",
        "\\(16\\)",
        "\\(50\\)",
        "\\(8\\)"
      ],
      "a": 0,
      "e": "\\(N(\\mu,\\sigma^2)\\): the second number is the variance, so \\(\\sigma=\\sqrt{16}=4\\)."
    },
    {
      "topic": "Normal distribution",
      "q": "\\(X\\sim N(70,\\,5^2)\\). Use the 68-95-99.7 rule to estimate \\(P(X>80)\\).",
      "o": [
        "\\(0.025\\)",
        "\\(0.05\\)",
        "\\(0.16\\)",
        "\\(0.0015\\)"
      ],
      "a": 0,
      "e": "80 is 2 SD above the mean. 95% lies within 2 SD, so 5% is outside, split equally: 2.5% above 80."
    },
    {
      "topic": "Normal distribution",
      "q": "A test has mean 70 and standard deviation 8. Find the z-score of a mark of 82.",
      "o": [
        "\\(1.5\\)",
        "\\(12\\)",
        "\\(-1.5\\)",
        "\\(0.67\\)"
      ],
      "a": 0,
      "e": "\\(z=\\dfrac{x-\\mu}{\\sigma}=\\dfrac{82-70}{8}=1.5\\), so the mark is 1.5 standard deviations above the mean."
    },
    {
      "topic": "Normal distribution",
      "q": "\\(X\\) is normally distributed with mean \\(\\mu\\). Find \\(P(X<\\mu)\\).",
      "o": [
        "\\(0.5\\)",
        "\\(0.68\\)",
        "\\(0.34\\)",
        "\\(1\\)"
      ],
      "a": 0,
      "e": "The normal curve is symmetrical about the mean, so half the area is on each side."
    },
    {
      "topic": "Normal distribution",
      "q": "Two normal curves have the same mean. Curve B has a larger \\(\\sigma\\) than curve A. How does curve B look?",
      "o": [
        "Wider and with a lower peak",
        "Narrower and with a higher peak",
        "Moved to the right",
        "Exactly the same shape"
      ],
      "a": 0,
      "e": "More spread means the area of 1 is stretched wider, so the peak must be lower. The centre stays the same."
    },
    {
      "topic": "Normal distribution",
      "q": "\\(X\\) is a continuous random variable. Find \\(P(X=12)\\).",
      "o": [
        "\\(0\\)",
        "\\(1\\)",
        "\\(0.5\\)",
        "It depends on the mean"
      ],
      "a": 0,
      "e": "For a continuous variable, probability is an area. A single value has no width, so its probability is 0."
    },
    {
      "topic": "Normal distribution",
      "q": "Heights are normally distributed with mean 160 cm and standard deviation 6 cm. About what percentage are between 148 cm and 172 cm?",
      "o": [
        "95%",
        "68%",
        "99.7%",
        "47.5%"
      ],
      "a": 0,
      "e": "148 and 172 are each 12 cm, or 2 SD, from the mean. About 95% lies within 2 SD."
    },
    {
      "topic": "Normal distribution",
      "q": "Scores are normally distributed with mean 60. About 16% of students scored above 72. Estimate the standard deviation.",
      "o": [
        "\\(12\\)",
        "\\(6\\)",
        "\\(16\\)",
        "\\(24\\)"
      ],
      "a": 0,
      "e": "16% above means 72 is 1 SD above the mean (50% − 34% = 16%). So \\(\\sigma=72-60=12\\)."
    },
    {
      "topic": "Normal distribution",
      "type": "open",
      "q": "Bags of rice have masses \\(X\\sim N(500,\\,10^2)\\) grams. Use the 68-95-99.7 rule to estimate \\(P(480<X<510)\\).",
      "model": "480 is 2 SD below the mean and 510 is 1 SD above.\nFrom 480 to 500: half of 95%, which is 47.5%.\nFrom 500 to 510: half of 68%, which is 34%.\nTotal: \\(47.5\\%+34\\%=81.5\\%\\), so \\(P\\approx 0.815\\).\nWatch for: sketch the curve and split it at the mean."
    }
  ]
});
