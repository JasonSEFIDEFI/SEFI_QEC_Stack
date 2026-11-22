# Calibration budget under lateral drift

Run from the Stack root with Python 3.10 or later.

```sh
python3 -m quantum.saddle_calibration
python3 -m unittest discover -s tests -p test_saddle_calibration.py -v
```

## Protocol

The saddle is $h(x,y)=x^2-y^2$. The two logical locations are (0,1)
and (1,0). If a common lateral displacement $(d_x,d_y)$ moves both locations,
the difference between their two surface-height changes is exactly
$2(d_x+d_y)$. The quadratic terms in the two changes cancel.

The synthetic differential vertical shift is
$d_x+d_y+k(d_x-d_y)$. The aligned channel has $k=0$ and the off-model
control has $k=3/4$. Both decoders receive the same lateral displacement
vector at evaluation time. Treat it as a noiseless pilot reading. The
actual differential height shift is available only during calibration and
to the evaluator. No observation of the unknown logical state is used.

The first calibration shot applies (1,0). A second shot, when counted,
applies (0,1). Both report exact differential height shifts. The saddle
fits one gain multiplying the surface-height feature. A conventional
shared-slope model uses one gain multiplying $d_x+d_y$. The conventional
independent-slope model learns the measured axis coefficient and uses zero
for an unmeasured coefficient. With two shots it learns both coefficients.

After calibration, every decoder is evaluated on the same 36 equally
weighted lateral displacements, the Cartesian product of ±0.5, ±1 and ±1.5
on both axes. These points are disjoint from the calibration shots. A fixed
controlled translation followed by the original saddle decoding leaves a
differential vertical residual equal to actual shift minus predicted shift.
The Gaussian height packet width is 0.5. The benchmark scores the mean
Bell overlap of the decoded states, including all evaluation cases.

## Results

| Model | Calibration shots | Aligned | Off-model |
|---|---:|---:|---:|
| No calibration | 0 | 0.7640 | 0.6578 |
| Saddle gain | 1 | 1.0000 | 0.6932 |
| Conventional shared slope | 1 | 1.0000 | 0.6932 |
| Conventional independent slopes, one axis | 1 | 0.8023 | 0.9823 |
| Conventional independent slopes, both axes | 2 | 1.0000 | 1.0000 |

The geometry supplies a one-parameter calibration rule. That saves one
axis measurement relative to a two-parameter fit in the aligned synthetic
channel. A conventional decoder with the same shared-slope assumption
gives identical predictions for every displacement. The result therefore
quantifies the value of a correct structural assumption. It establishes
no unique calibration advantage for the saddle in this two-location model.
The off-model control shows the cost of assuming the two slopes are equal.

An empirical test would need an independently specified physical
disturbance, noisy pilot readings, and a physical mapping from drift to
differential height. A multi-location layout could test whether one
surface predicts responses across placements with fewer calibration
measurements than competing models given the same physical constraints.

## Transfer to new logical locations

Run `python3 -B -m quantum.saddle_transfer` from the Stack root.

This benchmark evaluates 64 cases from four new location pairs and 16
lateral shifts per pair. The saddle decoder fits its gain from a unit
horizontal shift applied to one horizontal pair. The unconstrained
bilinear decoder can learn four independent coefficients from two shift
directions on two calibration pairs. Its one-shot control sets unmeasured
coefficients to zero. Every decoder receives the same noiseless lateral
shift reading at evaluation time. Fidelity is computed from the Gaussian
overlap after the predicted differential correction, with width 0.5.

For separation $(s_x,s_y)$ and lateral shift $(d_x,d_y)$, the saddle
predicts a differential height change of $2(s_xd_x-s_yd_y)$ before scaling.
The matched conventional model is given this same relationship. The two
synthetic drift fields are $x^2-y^2$ and $x^2-y^2+xy$. The extra cross
term makes no contribution on the one calibration shot, so the two fields
give the same first reading.

| Decoder | Calibration shots | Saddle-shaped drift | Cross-coupled drift |
|---|---:|---:|---:|
| Saddle | 1 | 1.0000 | 0.7652 |
| Conventional, same shape assumption | 1 | 1.0000 | 0.7652 |
| Conventional, unconstrained with one measured coefficient | 1 | 0.6476 | 0.6650 |
| Conventional, all four coefficients measured | 4 | 1.0000 | 1.0000 |

One measurement transferred to all four new pairs in the aligned synthetic
channel. The matched conventional decoder tied, and both lost fidelity
under the cross-coupled drift. The comparison measures how much an accurate
prior can save on calibration. It leaves open whether the saddle predicts
an independently specified physical disturbance with comparable accuracy.

## Independent disturbance with noisy calibration

Run `python3 -B -m quantum.saddle_noise_lab` to print a step-by-step
correction trace and the calibration budget comparison. The simulator uses
a synthetic periodic disturbance, cos(0.8x − 0.4y) + 0.6 sin(0.3x + y),
with no saddle term. This is a numerical stress test of the prediction,
with no asserted photonic correspondence.

Both fits use the same calibration readings, with Gaussian readout noise
of standard deviation 0.15 added to each simulated differential height
reading. Each tested budget repeats the four axis shots, with 64 seeded
calibration repeats. Evaluation uses the same 64 held-out cases as the
transfer benchmark. Both decoders receive the true lateral shift as an ideal
pilot reading. The actual differential vertical shift is withheld from the
decoder and used to score it.

For the traced example, both saddle heights change by +4, so the geometry
predicts no differential correction. The disturbance actually separates
the two height residuals by about 0.492, giving Bell fidelity about 0.943.
Across all cases, no correction averages 0.9357. At 32 calibration shots,
the saddle averages 0.9261 and the independent bilinear fit 0.9195.
Neither reaches the fixed 0.95 target at any tested budget. The geometry
makes the correction easy to trace and exposes why it misses this case.
A usability advantage over another code would need its own comparison.
