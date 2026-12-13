# Sharp reflected impulse in the two-branch Maxwell–Lorentz cell

**Theorem.** For the ringdowns of PC-000335, the maximum of the absolute reflected impulse difference divided by the common initial energy is $4\sqrt3/7$. Each sign has a two-dimensional space of equality states. The least attainable checker score is 989744.

## 1. Reduction to initial data

Use the dimensionless conventions of the task, with $b=48/25$, $\gamma=14/5$ and cell length $2\pi$. The equations $B_t=-E_x$, $(E+P)_t=-B_x$ and $P_{tt}+\gamma P_t+P=bE$ imply

$$
(EB)_t=\partial_x[-(E^2+B^2)/2]-P_t B,\qquad
u_t+\gamma P_t^2/b=-(EB)_x,
$$

where $u=(E^2+B^2)/2+(P_t^2+P^2)/(2b)$. The stress jump vanishes on the whole periodic cell, and both modes decay. Thus the time integral of the mean bulk force $P_tB$ equals the initial mean $\langle EB\rangle$. This does not discard a moment flux: multiplying the second equation by $x-\pi$ and integrating gives

$$
\langle EB\rangle=\partial_t\langle(x-\pi)(u+h)\rangle+(EB)(t,0),
\qquad h_t=\gamma P_t^2/b.
$$

Periodicity cancels the unweighted power jump, not the last term here. Nor does the argument set the stress jump to zero on a partial cell.

Write $y=(\Re Z_1,\Im Z_1,\Re Z_2,\Im Z_2)$ at time zero and $\lambda_1=(-3+4i)/5$, $\lambda_2=(-4+3i)/5$. For each branch the electric amplitude is $\Re Z_m$, the polarization is $\Re[(-1-\lambda_m^{-2})Z_m]$, and its derivative inserts a factor $\lambda_m$. The magnetic amplitudes are $-\Re(Z_1/\lambda_1)$ on the cosine and $\Re(Z_2/\lambda_2)$ on the sine. Taking the means of the quadratic products uses $\langle\sin^2x\rangle=\langle\cos^2x\rangle=1/2$ and $\langle\sin x\cos x\rangle=0$. The energy and impulse forms $y^T U y$ and $y^T J y$ are therefore

$$
U=\frac1{600}\begin{pmatrix}
357&-126&0&0\\-126&168&0&0\\0&0&574&-168\\0&0&-168&126
\end{pmatrix},\quad
2J=\frac1{10}\begin{pmatrix}
0&0&-1&3\\0&0&-4&0\\-1&-4&0&0\\3&0&0&0
\end{pmatrix}.
$$

Reflection $R=\operatorname{diag}(-1,-1,1,1)$ preserves $U$ and negates $J$ under congruence. Hence the objective is $|2y^TJy|/(y^TUy)$.

## 2. Spectrum and all extremizers

Both diagonal blocks of $U$ have positive leading entries and positive determinants. Thus $U$ is positive definite, and the signed quotient has the eigenvalue range of the real symmetric matrix $U^{-1/2}(2J)U^{-1/2}$. Direct expansion gives

$$
160000\det(CU-2J)=2401C^4-4704C^2+2304=(49C^2-48)^2.
$$

The verifier expands all 24 signed permutation products as polynomials over the rationals. In particular this is a polynomial identity, not a root fit. For $\sigma\in\{-1,1\}$ the complete eigenspace at $C=\sigma 4\sqrt3/7$ is the span of

$$
(30,0,9\sigma\sqrt3,37\sigma\sqrt3)^T,\qquad
(0,15,-6\sigma\sqrt3,-8\sigma\sqrt3)^T.
$$

Indeed, writing either vector as $a+\sqrt3\,d$ gives $14Ja=12\sigma Ud$ and $14Jd=4\sigma Ua$. The first two coordinates show independence. These four vectors exhaust the spectrum, and any nonzero vector in either span attains the absolute bound.

## 3. Rational attainment of the integer optimum

Every allowed sum of positively weighted squares has a positive semidefinite Gram matrix. Evaluating $CU-2J$ on a positive extremizer forces $C\ge4\sqrt3/7$. Squaring positive numbers gives the exact bracket

$$
49(989743)^2<48\cdot10^{12}<49(989744)^2.
$$

Consequently a ceiling score below 989744 is impossible. Set $C=989744/10^6=61859/62500$. Starting with $G=CU-2J$, take the current diagonal pivot $w=G_{ii}$ and the normalized column $a=G_{:i}/w$, then subtract $waa^T$. Positive definiteness at this rational $C$ makes all four pivots positive on their successive active blocks. They are

$$
\frac{7361221}{12500000},\quad\frac{433013}{2125000},\quad
\frac{10584929}{8118993750000},\quad\frac{774507}{4438383250000}.
$$

The residual is zero; the four forms are in `submission/certificate.json`. Reflection also certifies $CU+2J$. Since the submitted $C$ is exactly on the upper tick, its score meets the lower bound. No rounding assumption about $\sqrt3$ is needed.
