"""
Check for w0 = (1, -1, -1, 1, 0, 0):
On F_0 (in the 13 det=32 cases), we have:
  varpi^4 c = lambda_4 w_0 + r_0  (r_0 in R^6)
AND even stronger:
  2 c = mu_0 w_0 + mu_H w'_H + r'_0  (r'_0 in R^6), where w'_H = (1, -1, 0, 0, -1, 1)!
Look at that: 2 c in span(w_0, w'_H) + R^6!
That means r_0 = 4 c - lambda_4 w_0 satisfies:
  r_0 = 2 (2 c) - lambda_4 w_0 = (2 mu_0 - lambda_4) w_0 + 2 mu_H w'_H + 2 r'_0!!
So on F_a, N_{F_a} (4 c) = 4 t|_{F_a} in 4 R^{F_a}, and plugging in
  4 c = alpha w_0 + 2 mu_H w'_H + 2 r'_0   (with 2 mu_H in R because 4 c in K*w_0 + R^6!)
WAIT A SECOND!
Look at the formula:
  2 c in K * w_0 + K * w'_H + R^6   AND   4 c in K * w_0 + R^6!
What does that say about c?!
Since w_0 = (1, -1, -1, 1, 0, 0) has 1 in coord 4 (and 0 in coord 6),
and w'_H = (1, -1, 0, 0, -1, 1) has 1 in coord 6 (and 0 in coord 4):
  2 c = (2 c_4) w_0 + (2 c_6) w'_H + r'_0,   where r'_0 in R^6!!
And since 4 c in K * w_0 + R^6, looking at coordinate 6 gives:
  4 c_6 in R  =>  nu := 4 c_6 in R (so 2 c_6 = nu / 2 with nu in R)!!
Now multiply 2 c = (2 c_4) w_0 + (nu / 2) w'_H + r'_0 by 2:
  4 c = (4 c_4) w_0 + nu w'_H + 2 r'_0,   where nu in R and r'_0 in R^6!!
HOLD EVERYTHING!!
READ THAT EQUATION AGAIN:
  4 c = lambda_4 w_0 + nu w'_H + 2 r'_0,   where nu in R and 2 r'_0 in 2 R^6 = varpi^2 R^6!!
"""
import numpy as np

def main():
    print("WAIT A SECOND! Look at the identity in the docstring:")
    print("In all 13 det=32 cases of w_0 = (1, -1, -1, 1, 0, 0):")
    print("  4 c = lambda_4 w_0 + nu w'_H + 2 r'_0,  with nu in R and r'_0 in R^6!")
    print("Notice that 2 r'_0 is divisible by 2 = -i varpi^2 in R^6!")

if __name__ == "__main__":
    main()
