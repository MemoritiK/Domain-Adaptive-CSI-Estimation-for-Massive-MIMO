# Methodology

## 1. Data preparation

We use DeepMIMO channels for 105,250 users, each with 64 antennas and 64 subcarriers. The zero frequency is shifted to the centre, and only the 52 active subcarriers are kept. Each user's channel is then scaled to unit average power:

$$
\tilde H=\frac{H}{\sqrt{P}},\qquad P=\frac{1}{64\cdot 52}\sum_{a=1}^{64}\sum_{k=1}^{52}|H[a,k]|^2
$$

- $H$: original channel of one user (complex, 64 × 52)
- $\tilde H$: normalized channel, written as $H$ from here on
- $a$: antenna index
- $k$: active subcarrier index
- $P$: average power of that user's channel

Real and imaginary parts are stored as two input channels, giving a shape of (2, 64, 52).

The data is split in order, without shuffling, so that test users differ from training users.

| Train | Validation | Test |
| --- | --- | --- |
| 73,675 (70%) | 15,787 (15%) | 15,788 (15%) |

## 2. Simulating the noisy estimate

The model's input imitates a least-squares (LS) channel estimate, which is the true channel plus noise:

$$
H_{LS}=H+W,\qquad W\sim\mathcal{CN}(0,\sigma^2),\qquad \sigma^2=10^{-SNR/10}
$$

- $H_{LS}$: noisy channel estimate
- $W$: complex Gaussian noise
- $\sigma^2$: noise variance, split equally between the real and imaginary parts
- $SNR$: signal-to-noise ratio in dB

During training, the SNR is drawn uniformly from 0 to 35 dB for each sample, so one model learns to handle all noise levels.

Each noisy sample is scaled by its RMS value:

$$
r=\sqrt{\frac{1}{64\cdot 52}\sum_{a,k}|H_{LS}[a,k]|^2},\qquad x=\frac{H_{LS}}{r},\qquad y=\frac{H}{r}
$$

- $r$: RMS of the noisy sample
- $x$: model input
- $y$: training target

## 3. Derotation

A timing offset makes the phase rotate steadily across subcarriers. The model first removes this trend for each antenna, so the network only has to learn what remains.

**Phase slope**, the average phase step between neighbouring subcarriers:

$$
s_a=\angle\sum_{k\in\mathcal{P}} x[a,k+1]\;x^*[a,k]
$$

**Remaining common phase** after removing the slope:

$$
\varphi_a=\angle\sum_{k} x[a,k]\,e^{-js_a d_k}
$$

**Derotated input:**

$$
\rho[a,k]=e^{-j(s_a d_k+\varphi_a)},\qquad z[a,k]=x[a,k]\,\rho[a,k]
$$

- $s_a$: phase slope of antenna $a$ (radians per subcarrier)
- $\mathcal{P}$: pairs of adjacent active subcarriers (the pair across DC is skipped)
- $d_k$: position of subcarrier $k$, counted from the first active bin
- $\varphi_a$: common phase of antenna $a$
- $\rho$: correction applied to each value
- $z$: derotated input

## 4. SlimNet-16

SlimNet-16 is a small residual CNN. It splits filtering into separate frequency, antenna and feature-mixing steps to keep the cost low.

```mermaid
flowchart TD
    X["Input CSI<br/>(B, 2, 64, 52)"] --> DR["Phase Derotation<br/>Estimate phase slope and common phase offset"]

    DR --> H["Head<br/>Conv 1×1: 2 → 16 + ReLU<br/>(B, 16, 64, 52)"]

    H --> B1["TinyBlock 1<br/>c = 16, dilation = 1"]
    B1 --> B2["TinyBlock 2<br/>c = 16, dilation = 2"]
    B2 --> B3["TinyBlock 3<br/>c = 16, dilation = 4"]

    B3 --> T["Tail<br/>Conv 1×1: 16 → 2"]

    DR -.->|"Global skip"| ADD((" + "))
    T --> ADD

    ADD --> RR["Phase Rerotation<br/>Restore original phase reference"]
    RR --> Y["Output CSI<br/>(B, 2, 64, 52)"]

    classDef io fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef phase fill:#d1fae5,stroke:#059669,color:#064e3b
    classDef cnn fill:#ede9fe,stroke:#7c3aed,color:#3b0764
    classDef residual fill:#fef3c7,stroke:#d97706,color:#78350f

    class X,Y io
    class DR,RR phase
    class H,B1,B2,B3,T cnn
    class ADD residual
```

### TinyBlock

```mermaid
flowchart TD
    X["Input features<br/>(B, 16, 64, 52)"]

    X --> F["Depthwise Frequency Conv<br/>Kernel: 1×5<br/>Dilation: d = 1, 2, or 4"]

    F --> A["Depthwise Antenna Conv<br/>Kernel: 3×1"]

    A --> M["Pointwise Conv<br/>Kernel: 1×1<br/>16 → 16 feature mixing"]

    M --> BN["Batch Normalization<br/>BatchNorm2d(16)"]

    BN --> ADD((" + "))

    X -.->|"Local residual skip"| ADD

    ADD --> R["ReLU"]

    R --> Y["Output features<br/>(B, 16, 64, 52)"]

    classDef feature fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef operation fill:#ede9fe,stroke:#7c3aed,color:#3b0764
    classDef residual fill:#fef3c7,stroke:#d97706,color:#78350f

    class X,Y feature
    class F,A,M,BN,R operation
    class ADD residual
```

Each block adds a learned update to its input:

$$
u_{l+1}=\mathrm{ReLU}\big(u_l+B_l(u_l)\big)
$$

The network as a whole learns a correction to the derotated input, then restores the rotation:

$$
\hat y=\big(z+g_\theta(z)\big)\,\rho^*,\qquad \hat H=r\,\hat y
$$

- $B$: batch size
- $u_l$: features entering block $l$
- $B_l$: convolutions and BatchNorm inside block $l$
- $g_\theta$: head, blocks and tail together
- $\theta$: trainable weights
- $\rho^*$: conjugate of $\rho$, which undoes the derotation
- $\hat y$: output at the normalized scale
- $\hat H$: final channel estimate

The model has **1,330 trainable parameters** and needs about **4.0 M convolution MACs** per 64 × 52 grid. Each output value draws on 29 subcarriers and 7 antennas through the convolutions.

## 5. Training

The loss is the normalized error of each sample in dB, averaged over the batch:

$$
\mathcal L=\frac1B\sum_{i=1}^{B}10\log_{10}\left(\frac{\lVert\hat y_i-y_i\rVert^2}{\lVert y_i\rVert^2}+10^{-10}\right)
$$

- $\mathcal L$: training loss (lower is better)
- $i$: sample index in the batch
- $10^{-10}$: small constant that avoids log of zero

Using dB for each sample stops the noisiest samples from dominating the loss.

| Setting | Value |
| --- | --- |
| Epochs | 20 |
| Steps per epoch | 143, sampled randomly with replacement |
| Batch size | 512 |
| Optimizer | AdamW |
| Learning rate | 0.001, cosine decay per step |
| Weight decay | 0.0001 |
| Gradient clipping | maximum norm 1.0 |
| Hardware | two GPUs (PyTorch DataParallel) |
| Seeds | 0, 1, 2 (independent runs) |

After each epoch, the model is checked on the first 2,000 validation users. The checkpoint with the lowest mean NMSE across SNRs is kept.

## 6. Baselines

**LS** uses the noisy estimate directly.

**LMMSE** uses how subcarriers are correlated to filter the noise:

$$
R=\frac1M\sum_{m=1}^{M}h_mh_m^H,\qquad \hat h=R\,(R+\sigma^2I)^{-1}h_{LS}
$$

- $R$: 52 × 52 frequency covariance
- $h_m$: one antenna's training channel (52 values)
- $M$: number of antenna rows used, taken from up to 5,000 training users
- $h_m^H$: conjugate transpose
- $I$: identity matrix
- $h_{LS}$, $\hat h$: noisy and estimated channel of one antenna

**Ramp-compensated LMMSE** derotates each antenna first, filters it, then restores the rotation:

$$
W_a=U\,\mathrm{diag}\left(\frac{\lambda_i}{\lambda_i+\eta_a}\right)U^H,\qquad \eta_a=\frac{\sigma^2}{p_a}
$$

- $W_a$: filter for antenna $a$
- $U$, $\lambda_i$: eigenvectors and eigenvalues of the covariance of derotated, row-normalized training channels
- $\eta_a$: noise-to-signal ratio of antenna $a$
- $p_a$: estimated signal power, equal to measured power minus $\sigma^2$, with a lower limit of $0.01\sigma^2$

Both LMMSE versions are given the true noise variance.

## 7. Evaluation

$$
\mathrm{NMSE_{dB}}=10\log_{10}\left(\frac1N\sum_{i=1}^{N}\frac{\lVert\hat H_i-H_i\rVert^2}{\lVert H_i\rVert^2}\right)
$$

- $N$: number of test users
- $H_i$, $\hat H_i$: true and estimated channel of user $i$

A more negative value is better. All methods see the same test users and noise at 0, 5, ..., 35 dB. SlimNet-16 results are reported as the mean and standard deviation over the three seeds.

##  Derotation

### What is Derotation?

A timing offset can cause the CSI phase to rotate steadily across frequency subcarriers. This creates a **linear phase trend** across the frequency axis.

Derotation removes two components before passing CSI to the CNN:

1. **Phase slope:** Gradual phase change between neighboring subcarriers.
2. **Common phase:** A constant phase offset shared across subcarriers.

The objective is to remove predictable phase rotation so the CNN can focus on the remaining channel structure.

### 1. Understanding Phase

CSI is complex-valued:

$$
x[a,k]=I+jQ
$$

Every complex CSI value has:

- Magnitude: channel response strength.
- Phase: angle of the complex value.

Example:

| Subcarrier | CSI phase |
| --- | ---: |
| 1 | 40° |
| 2 | 50° |
| 3 | 60° |
| 4 | 70° |
| 5 | 80° |

The phase increases by 10° per subcarrier. This is called a **phase slope**.

### 2. Phase Slope ($s_a$)

The phase slope measures the average phase change between neighboring subcarriers for antenna $a$.

$$
s_a=\angle\sum_{k\in\mathcal P}x[a,k+1]x^*[a,k]
$$

**Why complex conjugate?**

Suppose two neighboring CSI values have phases 10° and 20°:

$$
x_1=e^{j10^\circ},\qquad x_2=e^{j20^\circ}
$$

Multiplying the second value by the conjugate of the first:

$$
x_2x_1^*=e^{j20^\circ}e^{-j10^\circ}=e^{j10^\circ}
$$

This extracts their phase difference (10°).

Summing these complex products across neighboring pairs and taking the angle gives the average phase slope.

- $x^*$: complex conjugate.
- $\mathcal P$: valid neighboring active-subcarrier pairs.
- The pair across DC is skipped because those subcarriers are not adjacent in frequency.

For our example:

$$
s_a=10^\circ=0.1745\text{ radians}
$$

### 3. Subcarrier Position ($d_k$)

$d_k$ represents the relative position of each active subcarrier, counted from the first active bin.

| Subcarrier | $d_k$ |
| --- | ---: |
| 1 | 0 |
| 2 | 1 |
| 3 | 2 |
| 4 | 3 |
| 5 | 4 |

The phase contribution caused by the slope is:

$$
s_ad_k
$$

For a slope of 10°:

| Subcarrier | $d_k$ | Phase contribution |
| --- | ---: | ---: |
| 1 | 0 | 0° |
| 2 | 1 | 10° |
| 3 | 2 | 20° |
| 4 | 3 | 30° |
| 5 | 4 | 40° |

### 4. Remaining Common Phase ($\varphi_a$)

Removing the phase slope does not necessarily remove all phase rotation. A constant phase offset may remain across every subcarrier.

Calculate it using:

$$
\varphi_a=\angle\sum_k x[a,k]e^{-js_ad_k}
$$

Example:

Original CSI phases:

$$
[40^\circ,50^\circ,60^\circ,70^\circ,80^\circ]
$$

After removing the 10° phase slope:

$$
[40^\circ,40^\circ,40^\circ,40^\circ,40^\circ]
$$

The remaining common phase is:

$$
\varphi_a=40^\circ
$$

The formula removes the estimated slope first and then finds the common phase from the resulting complex values.

### 5. Derotation

Now we know both:

- Phase slope: $s_a=10^\circ$.
- Common phase: $\varphi_a=40^\circ$.

Calculate the correction:

$$
\rho[a,k]=e^{-j(s_ad_k+\varphi_a)}
$$

Then apply it to the original CSI:

$$
z[a,k]=x[a,k]\rho[a,k]
$$

The negative sign means we rotate in the opposite direction to cancel the estimated phase.

Using our example:

| Subcarrier | Original phase | Correction phase | Corrected phase |
| --- | ---: | ---: | ---: |
| 1 | 40° | −40° | 0° |
| 2 | 50° | −50° | 0° |
| 3 | 60° | −60° | 0° |
| 4 | 70° | −70° | 0° |
| 5 | 80° | −80° | 0° |

The predictable phase slope and common phase have been removed.

### 6. How It Works in Our CSI CNN

Input CSI:

$$
x\in\mathbb C^{B\times64\times52}
$$

- $B$: batch size.
- 64: BS antennas.
- 52: active frequency subcarriers.

Derotation is performed independently for each antenna.

| Step | Operation |
| --- | --- |
| 1 | Calculate phase differences between neighboring subcarriers. |
| 2 | Estimate phase slope $s_a$ for each antenna. |
| 3 | Estimate common phase $\varphi_a$. |
| 4 | Calculate the opposite phase rotation $\rho$. |
| 5 | Multiply original CSI by $\rho$ to obtain derotated CSI $z$. |
| 6 | Pass the corrected CSI to the CNN. |

**Important considerations:**

- Derotation does not change CSI magnitude; it changes phase.
- It removes the estimated linear frequency-dependent phase trend and common phase offset.
- It does not guarantee that these components are entirely unwanted: genuine physical channel information can also contain linear phase trends and common phase offsets.
- Therefore, compare model performance with and without derotation to establish whether it improves channel estimation and generalization.

**Key intuition:** Estimate the predictable phase rotation, rotate CSI in the opposite direction, and let the CNN learn the remaining channel structure.
