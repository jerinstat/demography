# Video 8: Life Table: Derivations

## Title slide
1. Hello everyone. Welcome to the Demography lecture series. In this session we will derive the important relations of the life table, one by one. These derivations are frequently asked in the examination, so follow each step carefully.

## What we will derive
2. Here is our plan for today. First, we will show that p x is equal to l x plus 1 divided by l x.
3. Second, we will show that capital L x is equal to l x plus l x plus 1, the whole divided by 2, which is also equal to l x minus d x by 2. We will prove this in two ways.
4. Third, the relation capital T x is equal to capital L x plus capital T x plus 1.
5. Fourth, the relations for the curtate expectation and the complete expectation of life.
6. And finally, the relation between q x and the central mortality rate m x.

## Recall the columns
7. Before we start, let us recall the columns of the life table. l x is the number of persons alive at exact age x, out of the radix l 0.
8. d x is the number of persons dying between age x and x plus 1. So d x is equal to l x minus l x plus 1.
9. q x is the probability that a person aged x dies before reaching x plus 1. It is equal to d x divided by l x. And p x, the probability of surviving, is equal to 1 minus q x.
10. Capital L x is the number of years lived by the cohort between age x and x plus 1. Capital T x is the total number of years lived after age x. Now let us begin.

## 1. \ $p_x = l_{x+1}/l_x$
11. Derivation 1. We know that q x is equal to d x divided by l x, and d x is equal to l x minus l x plus 1.
12. Now, p x is equal to 1 minus q x, which is equal to 1 minus d x by l x.
13. Taking l x as the common denominator, this is equal to l x minus d x, the whole divided by l x.
14. Now substitute d x is equal to l x minus l x plus 1. We get l x minus, in brackets, l x minus l x plus 1, the whole divided by l x.
15. The two l x terms cancel, and we are left with l x plus 1 in the numerator. Therefore p x is equal to l x plus 1 divided by l x. That is, the probability of surviving one year is the number alive at x plus 1 divided by the number alive at x.

## 2. \ $L_x = \frac{1}{2}(l_x + l_{x+1})$ \ --- algebraic proof
16. Derivation 2, the first proof. We start with capital L x is equal to l x plus l x plus 1, the whole divided by 2. This is the average of the numbers alive at the start and at the end of the year.
17. Take l x by 2 outside. We get l x by 2 into, in brackets, 1 plus l x plus 1 by l x. From derivation 1, l x plus 1 by l x is equal to p x. So this is l x by 2 into 1 plus p x.
18. Now p x is equal to 1 minus q x. So we get l x by 2 into 2 minus q x, and q x is equal to d x by l x.
19. Multiplying out, l x by 2 into 2 is l x, and l x by 2 into d x by l x is d x by 2. Therefore capital L x is equal to l x minus d x by 2.

## 2. \ $L_x$ as an integral
20. Now the second proof, using integration. Capital L x is the total number of years lived by the cohort between age x and x plus 1. So capital L x is equal to the integral from 0 to 1 of l x plus t, d t.
21. We assume that deaths are uniformly distributed over the year. Then by time t, t into d x persons have died. So l x plus t is equal to l x minus t into d x, for t between 0 and 1.
22. Substitute this in the integral. Capital L x is equal to the integral from 0 to 1 of l x minus t d x, d t. Integrating, we get l x into t, from 0 to 1, minus d x into t square by 2, from 0 to 1.
23. Putting the limits, t from 0 to 1 gives 1, and t square by 2 gives one half. So capital L x is equal to l x minus d x by 2.
24. And since d x is equal to l x minus l x plus 1, this becomes l x plus l x plus 1, the whole divided by 2. So capital L x is the average number of persons alive in the interval x to x plus 1.

## 3. \ $T_x = L_x + T_{x+1}$
25. Derivation 3. By definition, capital T x is the total number of years lived after age x. So capital T x is equal to capital L x plus capital L x plus 1 plus capital L x plus 2, and so on.
26. In the same way, capital T x plus 1 is equal to capital L x plus 1 plus capital L x plus 2, and so on.
27. Subtracting the second from the first, all terms cancel except capital L x. So capital T x minus capital T x plus 1 is equal to capital L x. Therefore capital T x is equal to capital L x plus capital T x plus 1.
28. Remember the use of this relation. In a problem, the capital T x column is always built from the bottom of the table, going upwards.

## 4. \ Curtate expectation $e_x$
29. Derivation 4. The curtate expectation of life, e x, is the average number of complete years still to be lived by a person aged x. It is equal to l x plus 1 plus l x plus 2 plus l x plus 3 and so on, the whole divided by l x.
30. Similarly, e x plus 1 is equal to l x plus 2 plus l x plus 3 and so on, the whole divided by l x plus 1.
31. Now multiply the first equation by l x. e x into l x is equal to l x plus 1 plus the bracket l x plus 2 plus l x plus 3 and so on. But that bracket is exactly e x plus 1 into l x plus 1.
32. So e x into l x is equal to l x plus 1 into 1 plus e x plus 1. Dividing by l x, and using l x plus 1 by l x is equal to p x, we get e x is equal to p x into 1 plus e x plus 1.
33. This can also be written as e x by p x minus e x plus 1 is equal to 1.

## 4. \ Complete expectation $e_x^{0}$
34. Now the complete expectation of life, e x nought. It is the average number of years, including fractions of a year, still to be lived by a person aged x. It is equal to capital T x divided by l x.
35. Using capital L x is equal to l x plus l x plus 1 by 2, capital T x is equal to l x plus l x plus 1 by 2, plus l x plus 1 plus l x plus 2 by 2, and so on.
36. Look carefully. l x appears only once, with one half. Every other term, l x plus 1, l x plus 2 and so on, appears twice with one half, so each becomes a whole term. So capital T x is equal to l x by 2 plus l x plus 1 plus l x plus 2 and so on.
37. Dividing by l x, e x nought is equal to one half plus l x plus 1 plus l x plus 2 and so on, by l x. The second part is the curtate expectation e x. Therefore e x nought is equal to e x plus one half. The extra half year is the average part of a year lived in the year of death.

## 5. \ Central mortality rate $m_x$
38. Derivation 5. The central mortality rate m x is the death rate measured at the centre of the interval x to x plus 1. It is equal to d x divided by capital L x.
39. We proved that capital L x is equal to l x minus d x by 2. So m x is equal to d x divided by l x minus half d x.
40. Divide the numerator and the denominator by l x. Since d x by l x is equal to q x, we get q x divided by 1 minus half q x. Multiplying numerator and denominator by 2, m x is equal to 2 q x divided by 2 minus q x.
41. Now we solve for q x. Cross multiplying, 2 m x minus q x into m x is equal to 2 q x. Taking the q x terms together, q x into 2 plus m x is equal to 2 m x.
42. Therefore q x is equal to 2 m x divided by 2 plus m x. Also note, since capital L x is less than l x, the central mortality rate m x is always greater than q x.

## Summary
43. Let us summarise. p x is equal to l x plus 1 by l x. Capital L x is equal to l x plus l x plus 1 by 2, which is l x minus d x by 2.
44. Capital T x is equal to capital L x plus capital T x plus 1, and e x nought is equal to capital T x by l x.
45. e x is equal to p x into 1 plus e x plus 1, and e x nought is equal to e x plus one half.
46. And m x is equal to d x by capital L x, which gives q x is equal to 2 m x by 2 plus m x. Practise each derivation once in your notebook. In the next session, we will use these relations to construct a life table. Thank you.
