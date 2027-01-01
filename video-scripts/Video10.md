# Video 10: Gompertz and Makeham Laws

## Title slide
1. Hello everyone. Welcome back. In this session we will study the force of mortality, and the two famous laws of mortality: Gompertz's law and Makeham's law. We will derive the form of l x under each law. This is a ten mark question.

## Force of mortality
2. The force of mortality, mu x, is the instantaneous rate of death at exact age x.
3. mu x is equal to minus 1 by l x into d l x by d x. Since the derivative of log l x is 1 by l x into d l x by d x, we can also write mu x is equal to minus d by d x of log l x. The minus sign is there because l x decreases with age, so its derivative is negative.
4. Integrating, l x is equal to l nought into e raise to minus the integral of mu t from 0 to x. So if we have a formula for mu x, we get a formula for l x.
5. Such a formula is called a law of mortality. Laws of mortality are used to graduate, that is to smooth, observed life table values.

## Gompertz's hypothesis (1825)
6. Benjamin Gompertz, in 1825, made the following hypothesis. A person's power to resist death decreases with age, at a rate proportional to itself.
7. Measure this resistance by capital R x, equal to 1 by mu x. The resistance falls at a rate proportional to itself, so d R x by d x is equal to minus h into R x, where h is a positive constant.
8. Separate the variables: 1 by R x into d R x is equal to minus h d x. Integrating both sides, log R x is equal to minus h x plus a constant.
9. Taking exponentials, R x is equal to R nought into e raise to minus h x, where R nought is the resistance at age 0.

## Gompertz's law: the force of mortality
10. Since mu x is 1 by R x, mu x is equal to 1 by R nought into e raise to h x.
11. Now write capital B equal to 1 by R nought, and c equal to e raise to h. Then e raise to h x is equal to e raise to h, the whole raise to x, which is c raise to x.
12. So we get Gompertz's law: mu x is equal to B into c raise to x, where B is positive and c is greater than 1, since h is positive.
13. This means the force of mortality increases in geometric progression with age. Every year, mu x is multiplied by the same factor c.

## Gompertz's law: the form of $l_x$
14. Now we find l x. We know mu x is equal to minus d by d x of log l x. So minus d by d x of log l x is equal to B c raise to x. That is, d by d x of log l x is equal to minus B c raise to x.
15. Integrate both sides with respect to x. We use the result: the integral of c raise to x d x is equal to c raise to x divided by log c.
16. So log l x is equal to minus B by log c, into c raise to x, plus a constant capital C.

## Gompertz's law: the form of $l_x$ (continued)
17. Take exponentials. l x is equal to e raise to C, into e raise to minus B by log c into c raise to x. We can write this as e raise to C, into the quantity e raise to minus B by log c, the whole raise to c raise to x.
18. Put k equal to e raise to C, and g equal to e raise to minus B by log c. So l x is equal to k into g raise to c raise to x. This is the Gompertz curve.
19. Since B is positive and c is greater than 1, log c is positive, so log g is negative. Therefore g lies between 0 and 1.

## Makeham's law (1860)
20. Gompertz's law considers only deaths due to ageing. In 1860, William Makeham added a constant capital A, for deaths from chance causes, such as accidents and infections, which do not depend on age.
21. So Makeham's law is: mu x is equal to A plus B c raise to x. Here A is the age independent part, and B c raise to x is the ageing part.
22. As before, d by d x of log l x is equal to minus A minus B c raise to x. Integrating, log l x is equal to minus A x, minus B by log c into c raise to x, plus a constant C.
23. Taking exponentials, l x is equal to e raise to C, into e raise to minus A, the whole raise to x, into g raise to c raise to x. Writing s equal to e raise to minus A, that is log s equal to minus A, we get l x is equal to k into s raise to x into g raise to c raise to x. This is the Makeham curve.

## Gompertz's law as a special case
24. Finally, we show that Gompertz's law is a special case of Makeham's law. If capital A is zero, then s is equal to e raise to 0, which is 1. So s raise to x is 1, and l x becomes k into g raise to c raise to x, which is Gompertz's law.
25. Here is a summary table. Gompertz: mu x is equal to B c raise to x, and l x is equal to k g raise to c raise to x. Makeham: mu x is equal to A plus B c raise to x, and l x is equal to k s raise to x g raise to c raise to x.
26. Gompertz's law fits adult and old ages well. Makeham's law is better, because it also allows for accidental deaths.

## Worked example
27. A simple example. Under Gompertz's law with B equal to 0.0001 and c equal to 1.08, find mu 50.
28. mu 50 is equal to B into c raise to 50. That is 0.0001 into 1.08 raise to 50. 1.08 raise to 50 is 46.90. So mu 50 is equal to 0.00469.
29. So at age 50, the instantaneous death rate is about 4.7 per 1000 per year. In the next session we will study national and model life tables, and abridged life tables. Thank you.
