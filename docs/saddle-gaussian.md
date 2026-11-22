# When one saddle-directed reading is enough

The previous transfer benchmark used finite held-out perturbations. Here
we derive an exact result with noisy pilot readings. Run the two layouts
from the example with:

~~~sh
python3 -B -m quantum.saddle_gaussian
~~~

## Model

Hold the logical locations fixed and write their separation as $s$. The
lateral disturbance is $d$, and the pilot reading is $p=d+\eta$. Assume
$d$ and $\eta$ are independent, centered Gaussian vectors, with covariance
matrices $\Sigma$ and $\Gamma$. The channel's differential vertical shift
is $D=a^\mathsf{T}d$, where $a=As$ describes a locally quadratic drift
field with symmetric Hessian $A$. The drift field is defined independently
of the saddle.

The saddle supplies $c=Hs$, where $H=\operatorname{diag}(1,-1)$.
The actual saddle Hessian is $2H$. The factor of two is absorbed into the
decoder's fitted gain. The saddle decoder uses the scalar reading
$c^\mathsf{T}p$ and predicts a vertical shift difference
$g\,c^\mathsf{T}p$. As in the earlier model, a coherent conditional
translation applies the prediction. We score fidelity after tracing out
the height register.

## Exact comparison

Let $K=\Sigma+\Gamma$ be positive definite and $v=\Sigma a$. For fixed
nonzero separation the saddle-optimal gain and residual variance are

$$
g_*=\frac{c^\mathsf{T}v}{c^\mathsf{T}Kc},\qquad
V_{\rm saddle}=a^\mathsf{T}\Sigma a-
\frac{(c^\mathsf{T}v)^2}{c^\mathsf{T}Kc}.
$$

These follow by expanding
$\operatorname{Var}(D-g c^\mathsf{T}p)$ and completing the square.
Without correction the variance is $V_0=a^\mathsf{T}\Sigma a$. Thus the
optimal saddle correction strictly improves upon no correction exactly
when $c^\mathsf{T}v\ne0$. This assumes the population-optimal gain is
available. Calibration error can erase that improvement.

The unrestricted linear decoder uses both coordinates of $p$. Its weight
is $w_*=K^{-1}v$ and its variance is
$V_{\rm full}=a^\mathsf{T}\Sigma a-v^\mathsf{T}K^{-1}v$. In the jointly
Gaussian model it is also optimal over nonlinear predictors. Conditional
on $p$, the true shift is Gaussian with mean $w_*^\mathsf{T}p$ and constant
variance. The expected Gaussian packet overlap after applying a candidate
correction is maximized by centering the residual at zero.

Cauchy--Schwarz in the $K$ inner product gives
$V_{\rm saddle}\ge V_{\rm full}$. Equality holds exactly when
$K^{-1}v$ is a scalar multiple of $c$, including the zero case. This
is the mathematical condition for the saddle reading to retain all the
pilot information needed for correction. It does not require curvature
to create new quantum protection. A conventional decoder given the same
direction uses the same sufficient statistic.

For a real Gaussian height packet of width $\sigma$, the Bell overlap
conditional on residual $\delta$ is
$(1+\exp[-\delta^2/(8\sigma^2)])/2$. Integrating a centered Gaussian
residual of variance $V$ gives

$$
\overline F_{\rm e}=\frac12\left(1+
\frac{1}{\sqrt{1+V/(4\sigma^2)}}\right).
$$

Fidelity is strictly decreasing in residual variance. The comparisons
above therefore apply directly to mean Bell fidelity.

## Equal-length layout example

Use $A=\begin{pmatrix}5&3\\3&5\end{pmatrix}$ and $\Sigma=\Gamma=I$.
The drift has positive curvature in both principal directions and its
axes are rotated relative to the saddle. For $s=(3,-1)$,
$As=4Hs$, and one saddle-directed reading achieves the full decoder's
fidelity. For the reflected separation $s=(3,1)$ the two directions
differ and the saddle loses information. With $\sigma=5$:

| Separation | No correction | Saddle reading | Full pilot decoder |
|---|---:|---:|---:|
| $(3,-1)$ | 0.810087 | 0.872678 | 0.872678 |
| $(3,1)$ | 0.700805 | 0.715166 | 0.763523 |

These are comparisons at fixed separation within each row. Matching the
full decoder at one layout does not establish that this layout is globally
optimal. The practical claim to test is whether the saddle equation can
predict the useful pilot direction from independent device information and
whether that projection can be acquired directly at lower cost than the
two-coordinate reading. Computing the projection after measuring both
coordinates saves no physical measurement.
