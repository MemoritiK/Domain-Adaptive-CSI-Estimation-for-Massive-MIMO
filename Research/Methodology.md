# Methodology

## Step 1: Deepmimo Data Genetration

### Purpose

Generate the simulation-domain ground-truth channels used to train the CNN channel estimator. The dataset is generated using ray-tracing-based DeepMIMO v3 and configured to match the antenna array of the real massive-MIMO testbed (RENEW).

### Scenario and Geometry

| Item | Setting |
| --- | --- |
| Tool | DeepMIMO v3 (`DeepMIMOv3`) |
| Scenario | `I3_2p4` (indoor, 2.4 GHz) |
| Active base station | BS index 1 |
| User grid | `user_rows = 1..1000` (rows of the scenario user grid) |

### Antenna Configuration

| Item | Setting |
| --- | --- |
| BS array | 64 × 1 uniform linear array (64 elements) |
| BS element spacing | 0.5 λ |
| UE array | 1 × 1 (single antenna) |

### OFDM Configuration

| Item | Setting |
| --- | --- |
| OFDM channels | 1 |
| Subcarriers (FFT size) | 64 |
| Bandwidth | 0.005 GHz (5 MHz) |

### Propagation

- Maximum multipath components retained per user: 10 (`num_paths = 10`).

### Output Format

- **Raw DeepMIMO channel tensor:** `[N_users, 1 (UE ant), 64 (BS ant), 64 (subcarriers)]`.
- The singleton UE-antenna axis is removed using `np.squeeze(axis=1)`, resulting in:

$$
H \in \mathbb{C}^{N_{\text{users}}\times64\times64}
$$

Dimensions: users × BS antennas × subcarriers.

- **Data type:** Complex.
- **Output file:** `deepmimo_ground_truth.npy`.


## Step 2: RENEW Exploration

### **1. Experimental Setup**

The real-world channel measurements are obtained from the **RENEW Indoor Mobile Massive MIMO Dataset**, collected using the Rice University RENEW massive MIMO testbed. The experiment uses an indoor base station with a 64-antenna array and seven software-defined radio (SDR) clients.

The dataset contains uplink pilot measurements collected using IEEE 802.11 Long Training Sequence (LTS) pilots.

#### **1.1 Hardware and Measurement Configuration**

| Parameter | Configuration |
| --- | --- |
| Dataset | RENEW Indoor Mobile Massive MIMO |
| Measurement environment | Indoor |
| Base station antennas | 64 |
| SDR clients / pilot users | 7 |
| Antenna configuration | 64 BS antennas, single-antenna users |
| Carrier frequency | 3.6 GHz |
| Sampling rate | 5 MHz |
| Pilot sequence | IEEE 802.11 LTS |
| Modulation metadata | QPSK |
| Measurement scenario | Static NLoS and mobile LoS |
| Total recorded frames | 2,001 |

#### **1.2 OFDM and Pilot Configuration**

The RENEW measurement uses the following OFDM parameters:

| Parameter | Value |
| --- | --- |
| FFT size | 64 |
| Cyclic prefix (CP) length | 16 samples |
| OFDM symbol length | 80 samples |
| Occupied subcarriers | 52 |
| Null subcarriers | 12 |
| Pilot repetitions per slot | 10 |
| Prefix length | 160 samples |
| Postfix length | 160 samples |
| Total complex samples per slot | 1,120 |

Each recorded slot contains:

- 160 complex samples of prefix.
- 10 repeated OFDM symbol durations, each containing 64 useful samples and 16 CP samples.
- 160 complex samples of postfix.

Thus, 1120 = 160 + 10(64+16) + 160. 

The 64-point FFT provides 64 frequency-domain subcarriers, of which 52 are occupied by the LTS pilot sequence and 12 are null subcarriers.

### **2. Dataset Extraction and Preprocessing**

#### **2.1 HDF5 Dataset Structure**

The measurements are stored in HDF5 format. Two principal datasets are available:

<table>
<colgroup><col width="313"><col width="313"><col width="425"></colgroup>
<thead>
<tr><th>Dataset</th><th>Shape</th><th>Dimensions</th></tr>
</thead>
<tbody>
<tr><td><code>Pilot_Samples</code></td><td>(2001, 1, 7, 64, 2240)</td><td>Frames, Cells, Users, BS Antennas, IQ values</td></tr>
<tr><td><code>UplinkData</code></td><td>(2001, 1, 1, 64, 2240)</td><td>Frames, Cells, Slots, BS Antennas, IQ values</td></tr>
</tbody>
</table>

The final dimension contains 2,240 interleaved integer values representing 1,120 complex samples.

### **2.2 Frame Selection and IQ Conversion**

To make the processing computationally manageable, the first 200 frames are selected from the 2,001 available frames. The measurements are read in chunks of 50 frames to reduce memory overhead.

The raw measurements are stored as signed 16-bit integers (`int16`) in interleaved I/Q format. They are converted into complex-valued samples using:

$$
x[n]=\frac{I[n]+jQ[n]}{2^{15}}
$$

- $I[n]$ represents the in-phase component.
- $Q[n]$ represents the quadrature component.
- $2^{-15}$ is the amplitude scaling factor.

The resulting complex-valued dataset has dimensions:

$$
Z\in\mathbb{C}^{200\times7\times64\times1120}
$$

### **2.3 Signal Integrity and Power Analysis**

Before estimating the channel, basic signal-quality checks are performed.

**A. ADC range and clipping check**

The raw integer measurements are inspected to determine whether the received signals approach the 16-bit ADC limits.

Observed values:

| Measurement | Result |
| --- | --- |
| Minimum raw value | -14,736 |
| Maximum raw value | 14,160 |
| Fraction at full scale | 0.00 |

No full-scale samples were observed in the inspected frames, suggesting that ADC clipping is not a concern in this subset.

**B. Payload-to-idle power analysis**

The average signal power is calculated separately for the payload and idle-prefix regions.

$$
P_{\text{payload}}= \mathbb{E}[|Z_{\text{payload}}|^2]
$$

$$
P_{\text{idle}}= \mathbb{E}[|Z_{\text{idle}}|^2]
$$

The payload-to-idle power ratio is:

$$
R_{\text{dB}}= 10\log_{10} \left( \frac{P_{\text{payload}}}{P_{\text{idle}}} \right)
$$

The observed median power measurements are:

| User | Payload Power (dB) | Payload/Idle (dB) |
| --- | --- | --- |
| 0 | -45.37 | 11.62 |
| 1 | -38.16 | 20.04 |
| 2 | -41.14 | 16.15 |
| 3 | -42.52 | 14.28 |
| 4 | -32.70 | 24.48 |
| 5 | -34.21 | 24.23 |
| 6 | -29.36 | 29.39 |

These measurements indicate that the received signal power varies considerably across users, reflecting differences in their propagation conditions and received signal strengths.

The reported payload powers are based on IQ samples scaled by $2^{-15}$. They are digital signal-power measurements, not calibrated received power in dBm.

### **3. OFDM Demodulation and Frequency-Domain Signal Extraction**

#### **3.1 FFT Window Alignment**

The time-domain received signal must be segmented correctly before performing OFDM demodulation.

The recorded slot starts with a 160-sample prefix. Each OFDM symbol contains a 16-sample cyclic prefix followed by 64 useful samples.

Therefore, the FFT window begins at:

$$
n_{\text{FFT}}=160+16=176
$$

The first 64 useful samples are extracted after the cyclic prefix, and the process is repeated for all ten OFDM repetitions.

The FFT window is defined as:

$$
Y_k=\operatorname{FFT} \left( Z[176+80k:176+80k+64] \right)
$$

where $k=0,1,\ldots,9$ for repetitions.

A 64-point FFT is applied to each extracted OFDM symbol, followed by `fftshift` to arrange the frequency-domain subcarriers in DC centered order.

The resulting frequency-domain received signal is: $Y\in\mathbb{C}^{200\times7\times64\times10\times64}$

Its dimensions represent:$(\text{Frames},\text{Users},\text{Antennas}, \text{Repetitions},\text{Subcarriers})$

#### **3.2 FFT Window Validation**

To validate the selected FFT window position, a window-offset sweep is performed.

Different FFT starting positions around the nominal position of 176 samples are tested.

For each position, the ratio of null-subcarrier power to active-subcarrier power is calculated:

$$
R_{\text{null}}= 10\log_{10} \left( \frac{\mathbb{E}[|Y_{\text{null}}|^2]} {\mathbb{E}[|Y_{\text{active}}|^2]} \right)
$$

The resulting curve helps assess whether the FFT window is properly aligned with the OFDM symbols. A lower null-to-active power ratio generally indicates better alignment.

This provides a practical validation of the demodulation window before channel estimation.

### **4. Least Squares (LS) Channel Estimation**

After OFDM demodulation, the received frequency-domain signal is used to estimate the channel.

The known IEEE 802.11 LTS pilot sequence is represented by: $X\in\mathbb{C}^{64}$

The sequence contains 52 nonzero pilot subcarriers and 12 null subcarriers.

For each frame, user, BS antenna, OFDM repetition, and active subcarrier, the LS channel estimate is calculated as:

$$
\boxed{ \hat{H}_{\text{LS}}(k)= \frac{Y(k)}{X(k)} }
$$

This follows the standard pilot-based channel estimation model:

$$
Y(k)=H(k)X(k)+N(k) 
$$

The resulting LS estimates have dimensions:

$$
\boxed{ \hat{H}_{\text{LS}} \in \mathbb{C}^{200\times7\times64\times10\times52}}
$$

| Dimension | Meaning |
| --- | --- |
| 200 | Selected measurement frames |
| 7 | Independent users |
| 64 | BS antennas |
| 10 | Repeated LTS OFDM symbols |
| 52 | Active frequency subcarriers |

At this stage, LS estimation is performed independently for all ten pilot repetitions. No averaging across repetitions is applied in the current implementation.

### **5. SNR Estimation and Signal Quality Assessment**

The SNR was estimated for every frame, user, antenna, and LTS repetition using the received frequency-domain signal.

Noise power was estimated from the 11 edge null subcarriers, while signal power was estimated from the 52 active subcarriers. The SNR was calculated as:

$$
\mathrm{SNR}_{dB}
=10\log_{10}\left(
\frac{P_{\mathrm{active}}-P_{\mathrm{noise}}}
{P_{\mathrm{noise}}}
\right)
$$

A numerical lower bound was applied to avoid invalid logarithms. The SNR was then averaged across the 10 repetitions to obtain snr_fua, representing the SNR of each frame, user, and antenna.

#### Identification of Signal-Free Measurements

To identify unreliable measurements, NaN SNR values were replaced with −99 dB and measurements below 3 dB were classified as signal-free.

The signal-free fraction was calculated separately for each user and across four groups of 16 antennas.

Users 0–5 exhibited approximately 16–18% signal-free measurements, whereas user 6 exhibited only approximately 1%. The fractions were nearly identical across antenna groups, indicating that the low-SNR measurements were not concentrated in a particular section of the antenna array.

An additional check found only two completely zero received spectra, both belonging to user 0. Therefore, most low-SNR measurements contained received samples rather than being entirely empty.

#### Temporal Consistency and Channel Stability

Once unreliable measurements have been identified, the next step is to investigate whether the estimated channels remain consistent across consecutive frames using Lag-1 Channel Correlation.

For this analysis, measurements with SNR above 15 dB are selected as clean measurements.

The channel correlation between consecutive frames is calculated using:

$$
\rho =
\frac{
\left|\sum H_f H_{f+1}^{*}\right|
}{
\|H_f\|\|H_{f+1}\|
}
$$

Here, $H_f$ and $H_{f+1}$ represent the flattened channel estimates from two consecutive frames.

Only antenna and frame entries that satisfy the clean-measurement condition in both consecutive frames are included.

#### Dominant Spatial Components (Eigenvalue Energy)

The next analysis investigates how much of the channel energy is represented by the dominant eigencomponents.

Before calculating the covariance matrix, each clean channel sample is normalized by its RMS channel magnitude:

$$
H_n =
\frac{H_{\mathrm{dr}}}
{\sqrt{\operatorname{mean}(|H_{\mathrm{dr}}|^2)}}
$$

The covariance matrix is then calculated, and its eigenvalues are sorted in descending order.

The cumulative energy is defined as:

$$
E_k =
\frac{\sum_{i=1}^{k}\lambda_i}
{\sum_i\lambda_i}
$$

where $\lambda_i$ represents the $i$-th eigenvalue.

The first eigencomponent captures approximately 94.79% of the total energy, while the first two capture 98.85%.

### 6. Spatial Phase Consistency Across Antennas

f = frame, u = user, a = antenna, k = subcarrier, N = FFT_SIZE

**Phase slope**

A time delay causes a progressively greater phase shift across subcarriers. The phase difference between two consecutive active subcarriers is calculated using $H[k+1]H^*[k]$ , where $H^*[k]$ is the complex conjugate of the channel estimate at subcarrier k. The angle of this product gives the phase difference between the two subcarriers.

These complex products are summed across all consecutive active-subcarrier pairs before taking the angle. This provides a magnitude-weighted estimate of the average phase difference. Pairs separated by inactive subcarriers (such as the DC null) are excluded to ensure that only consecutive subcarriers are compared.

$$
\boxed{
s = \angle\left(\sum_{k} H[k+1]\,H^{*}[k]\right)
}
$$

**Delay ($\tau$)**

The estimated phase slope is converted into a delay measured in samples. This is based on the relationship between a time delay and the corresponding linear phase variation across OFDM subcarriers.

$$
\boxed{\tau = -\frac{sN}{2\pi}}
$$

where $s$ is the estimated phase slope and $N$ is the FFT size (64).

**Use:** Estimates the relative timing delay at each BS antenna, indicating how much later the received signal appears.

**Phase Ramp Removal**

The estimated phase slope is removed from the channel response by applying the opposite phase variation across subcarriers.

$$
\boxed{
H_{\mathrm{rr}}[k] = H[k]\exp\left(-js(k-k_0)\right)
}
$$

where $k_0$ is the first active subcarrier.

**Use:** Compensates for the estimated linear phase variation caused by timing delay, producing a channel response with a reduced phase slope across subcarriers.

**Row Phase and Flattened Channel**

After removing the phase ramp, the remaining common phase offset for each antenna is estimated by taking the angle of the sum across active subcarriers.

$$
\boxed{
\mathrm{ph} = \angle\left(\sum_k H_{\mathrm{rr}}[k]\right)
}
$$

This phase offset is then removed from the channel response:

$$
\boxed{
H_{\mathrm{dr}}[k] = H_{\mathrm{rr}}[k]\exp(-j\,\mathrm{ph})
}
$$

**Use:** Separates the antenna-specific common phase offset from the remaining frequency-dependent channel response. The resulting $H_{\mathrm{dr}}$ retains the finer channel frequency variations after the estimated linear phase ramp and common phase offset are removed.

**Relative Phase**

The phase of a reference antenna is subtracted from the phase of every antenna:

$$
\boxed{
\mathrm{rel}[a] = \mathrm{ph}[a]-\mathrm{ph}[\mathrm{ref}]
}
$$

**Use:** Removes the phase offset common to the antenna array at a given frame, allowing the relative phase stability across BS antennas to be examined.


## Step 3: SlimNet Initial Training

[[Training Methodology]]

## Step 4: Adaptation on RENEW

### 4.1 Overview

We take SlimNet channel estimators that were already trained, and fine-tune them on measured RENEW data without any ground-truth channel. The same pipeline runs separately on two recordings, D1 and D2.

The key idea is that each uplink slot repeats the same pilot 10 times. One repetition serves as the noisy input. The other nine, averaged, serve as a cleaner target.

The procedure has six stages:

1. Compute a least-squares (LS) estimate for every pilot repetition and measure its noise.
2. Keep only the users that are actually transmitting.
3. Build a leave-one-out reference from the other repetitions.
4. Split the frames in time into adaptation, validation and test sets.
5. Fine-tune SlimNet on the adaptation set and pick the best checkpoint on validation.
6. Score the result on the test set and compare it with LS and the unadapted (zero-shot) model.

### 4.2 Data and signal processing

Each recording holds uplink pilots from 7 users received on 64 antennas. Each slot has 1120 complex samples containing 10 repetitions of the 64-point long training symbol (LTS), each with a 16-sample cyclic prefix. Raw 16-bit I/Q values are scaled by 2⁻¹⁵.

| Setting | D1 | D2 |
| --- | --- | --- |
| Recording (from file name) | static NLoS + mobile LoS, back and forth | static LoS + mobile LoS, filmed |
| First frame | 34 | 36 |
| Frames used | 300 | 300 |
| First FFT window (sample) | 176 | 174 |
| Phase correction | none | yes (2-sample shift) |

#### LS estimate

For frame f, user u, antenna a, repetition k and subcarrier m, the received value after the FFT is Y = H·X + N. Here H is the channel, X is the known pilot (±1) and N is noise. The FFT window of repetition k starts 80k samples after the first one. Dividing by the pilot on the 52 active subcarriers gives:

$$
\hat{H}_{k}[a,m] = \frac{Y_{k}[a,m]}{X[m]} = H[a,m] + \tilde{N}_{k}[a,m]
$$

Since |X| = 1, the division does not change the noise power. The LS estimate is therefore the true channel plus noise.

#### Aligning D2 with D1

D2's window starts Δ = 2 samples earlier. A time shift appears in frequency as a phase that grows linearly with subcarrier index, so it is removed as follows, with m measured from the DC subcarrier:

$$
\hat{H}^{D2}_{k}[a,m] \leftarrow \hat{H}^{D2}_{k}[a,m] \; e^{\,j 2\pi m \Delta / 64}
$$

Both datasets then follow the same phase convention, so the pretrained model sees comparable inputs.

#### Noise power

11 edge subcarriers (set G) carry no pilot, so whatever appears there is noise:

$$
\sigma^{2}_{f,u,a,k} = \frac{1}{11} \sum_{m \in G} \left| Y_{f,u,a,k}[m] \right|^{2}
$$

#### SNR and activity mask

Let P be the mean received power on the 52 active subcarriers. The SNR of one user in one repetition, pooled over all antennas, is:

$$
\gamma_{f,u,k} = 10 \log_{10} \frac{\sum_{a} \max\left(P_{f,u,a,k} - \sigma^{2}_{f,u,a,k},\, 0\right)}{\sum_{a} \sigma^{2}_{f,u,a,k}}
$$

A (frame, user) pair is **active** if the median of γ over its 10 repetitions exceeds 5 dB. Inactive pairs are discarded. Each repetition of an active pair gives one sample: a complex 64 × 52 grid (antenna × subcarrier), stored as two real channels (real and imaginary).

### 4.3 Label-free reference and data split

#### Leave-one-out reference

Measured data has no true channel H. Instead, the target for repetition k is the average of the **other 9** repetitions.

The repetitions can differ by a common phase, for example from residual frequency offset. A plain average would partly cancel the signal, so each repetition j is first rotated onto repetition k, separately for every antenna:

$$
\theta_{kj,a} = \angle \sum_{m} \hat{H}_{k}[a,m] \, \hat{H}_{j}^{*}[a,m]
$$

$$
R_{k}[a,m] = \frac{1}{9} \sum_{j \neq k} e^{\,j\theta_{kj,a}} \, \hat{H}_{j}[a,m]
$$

Averaging 9 independent noise terms reduces the noise power by about 9 times. Its expected value per bin is known:

$$
\sigma^{2}_{R,k}[a] = \frac{1}{81} \sum_{j \neq k} \sigma^{2}_{a,j}
$$

#### Why a noisy target works

The noise in the reference comes from different repetitions than the noise in the input. The network cannot predict it from the input. So, in expectation:

$$
\mathbb{E}\,\| f_\theta(\hat{H}_k) - R_k \|^{2} \approx \mathbb{E}\,\| f_\theta(\hat{H}_k) - H \|^{2} + \mathbb{E}\,\| R_k - H \|^{2}
$$

Here H is the channel in repetition k's phase. The last term does not depend on the network weights θ. Minimising the error against R therefore pushes the network towards the true channel. This is the Noise2Noise principle.

It assumes the channel is constant over the 10 repetitions apart from that phase. The independence is also approximate, because θ is estimated using repetition k.

#### Split in time

Frames are split chronologically. Indices below count from each dataset's first frame.

| Set | Frames | Purpose |
| --- | --- | --- |
| Adaptation pool | 0–129 (only 0–49 used) | gradient updates |
| Validation | 130–149 | checkpoint selection |
| Test | 150–299 | final score only |

The three sets share no frames, and the code asserts this. Test data therefore never influences training or model selection. Here n = 50 refers to training frames; checkpoint selection also uses the 20 unlabelled validation frames.

### 4.4 SlimNet and derotation

#### Input scaling

Each grid x is divided by its root-mean-square magnitude r, and the output is multiplied back. This makes the network independent of the received power level.

$$
r = \sqrt{\frac{1}{64 \cdot 52} \sum_{a,m} |x[a,m]|^{2}}, \qquad \hat{y} = r \, f_\theta(x / r)
$$

#### Derotation

A timing offset adds a phase slope across subcarriers, and the carrier adds a constant phase. Both vary between measurements and are easy to remove by calculation, so the network does not have to learn them.

For each antenna, the slope s is estimated from neighbouring subcarrier pairs (excluding the pair that straddles DC):

$$
s_a = \angle \sum_{\text{adjacent } m} x[a,m+1] \, x^{*}[a,m]
$$

The remaining common phase is then:

$$
\phi_a = \angle \sum_{m} x[a,m] \, e^{-j s_a m}
$$

The network receives the flattened signal, and the same rotation is restored on its output:

$$
x_0[a,m] = x[a,m] \, e^{-j(s_a m + \phi_a)}, \qquad \hat{y}[a,m] = g_\theta(x_0)[a,m] \, e^{+j(s_a m + \phi_a)}
$$

#### Network

SlimNet (c = 16 channels) predicts a correction that is added to its input:

$$
g_\theta(x_0) = x_0 + \text{Tail}\big(\text{Blocks}(\text{ReLU}(\text{Head}(x_0)))\big)
$$

- **Head:** a 1 × 1 convolution from 2 to 16 channels.
- **Three blocks:** each applies a 1 × 5 depthwise convolution along frequency (dilation 1, 2, 4), then a 3 × 1 depthwise convolution along antennas. A 1 × 1 convolution mixes channels, followed by batch normalisation, a skip connection and ReLU.
- **Tail:** a 1 × 1 convolution from 16 back to 2 channels.

The model has 1,330 trainable parameters. Through the three blocks, each output draws on 29 subcarrier positions and 7 neighbouring antennas.

### 4.5 Adaptation procedure

Adaptation is **full**: all SlimNet weights are updated, starting from a pretrained checkpoint. Batch-normalisation statistics also update on RENEW data.

#### Loss

Each sample's squared error is divided by the expected noise energy E of its input, then averaged over a batch of B = 128:

$$
E_i = 52 \sum_{a=1}^{64} \sigma^{2}_{i,a}
$$

$$
\mathcal{L}(\theta) = \frac{1}{B} \sum_{i=1}^{B} \frac{\| r_i f_\theta(x_i / r_i) - R_i \|_F^{2}}{E_i}
$$

This puts strong and weak users on a common scale. It also makes the value easy to read, assuming similar noise in all repetitions:

- Leaving the input unchanged gives about 1 + 1/9 ≈ 1.11.
- A perfect denoiser gives about 1/9 ≈ 0.11, which is the noise left in the reference.

#### Optimisation and checkpoint selection

| Item | Value |
| --- | --- |
| Optimiser | AdamW, no weight decay |
| Learning rate | 3 × 10⁻⁴ |
| Steps | 1000 |
| Batch size | 128, sampled with replacement |
| Gradient clipping | norm 1.0 |
| Validation | every 25 steps |

The validation loss is the same ratio, averaged over all validation samples. The weights with the lowest validation loss are kept. Step 0, the unadapted model, is also a candidate.

#### Repeated runs

Three checkpoints from different **training seeds** are each adapted with three **adaptation seeds**, giving 9 runs per dataset. The adaptation seed controls which samples form each batch.

### 4.6 Evaluation

#### Noise-corrected NMSE

The test reference R still contains noise, which would make every method look worse than it is. Its expected energy is therefore subtracted from both the error and the signal power. For test sample i:

$$
C_i = 52 \sum_{a} \sigma^{2}_{R,i}[a]
$$

$$
\rho_i = \frac{\| \hat{y}_i - R_i \|_F^{2} - C_i}{\max\left(\| R_i \|_F^{2} - C_i,\; 10^{-12}\right)}
$$

$$
\text{NMSE}_{\text{dB}} = 10 \log_{10} \left( \frac{1}{N} \sum_{i=1}^{N} \rho_i \right)
$$

Lower is better. The ratios are averaged first and converted to dB afterwards.

#### Methods compared

- **LS:** the single-repetition estimate, unchanged.
- **Zero-shot:** the pretrained SlimNet with no update on RENEW.
- **Adapted:** the SlimNet after the procedure in 4.5.

The adaptation gain is the zero-shot NMSE minus the adapted NMSE, in dB.

#### Reporting

Results are given overall, per user and per SNR bin (5–10, 10–15, 15–20, 20–25, 25–30 and 30–40 dB). A bin is reported only if it has at least 20 test samples.

For each training seed, the three adaptation runs are averaged. The final figure is the mean ± sample standard deviation across the three training seeds. D1 and D2 are processed and reported separately: each is adapted on its own frames, starting again from the pretrained checkpoints.

## Step 5: Cross-session comparison

### 5.1 Objective

Step 4 adapts SlimNet to one recording. Step 5 asks whether that adaptation still helps on a different recording. Every model is scored on the test frames of both D1 and D2. Nothing is trained in this step.

- **Same-session:** adapted on a session and tested on later frames of that session.
- **Cross-session:** adapted on one session and tested on the other.

### 5.2 Methods compared

| Method | What it learns from | Models per source |
| --- | --- | --- |
| LS | nothing | none |
| LMMSE (covariance from D1 or D2) | adaptation frames of that session | one covariance |
| SlimNet zero-shot | pretraining only | 3 training seeds |
| SlimNet adapted on D1 or D2 | adaptation frames of that session | 3 training seeds × 3 adaptation seeds |

The data processing, frame split and leave-one-out reference are the same as in Step 4, applied separately to each session. The zero-shot checkpoints used for D1 and D2 are verified to have identical weights, so both adaptations start from the same point.

### 5.3 LMMSE baseline

LMMSE is a linear filter that uses the correlation between subcarriers. It is applied to the 52 subcarriers of one antenna and one pilot repetition at a time.

#### Derotation

As in SlimNet, a phase slope $s$ and a common phase $\phi$ are estimated from each row and removed:

$$
r[m] = e^{-j(s\,k[m] + \phi)}, \qquad z_d = r \odot z
$$

Here $k[m]$ is the position of subcarrier $m$, and $\odot$ means element-wise multiplication. This makes rows comparable, so that one covariance matrix can describe them.

#### Covariance estimate

No true channel is available. The covariance is therefore estimated from the leave-one-out references of the first $n$ adaptation frames, the same frames the adapted networks train on. Each reference row is derotated and scaled to unit average power, giving $u_i$. Then:

$$
\hat{C} = \frac{1}{N} \sum_{i=1}^{N} u_i u_i^{H} - \eta I
$$

$N$ is the number of rows, and $\eta$ is the average fraction of reference energy that is noise. Subtracting $\eta I$ removes the noise bias on the diagonal.

The matrix is decomposed as $\hat{C} = U \Lambda U^{H}$, and negative eigenvalues are set to zero.

#### Filtering

For each noisy test row, the signal power is estimated from the noise variance $\sigma^2$ measured on the null subcarriers:

$$
p = \max\left( \frac{1}{52} \sum_{m} |z_d[m]|^2 - \sigma^2,\; 0.01\,\sigma^2 \right)
$$

Each eigen-direction then receives a gain between 0 and 1:

$$
g_i = \frac{\lambda_i}{\lambda_i + \sigma^2 / p}
$$

$$
\hat{h} = r^{*} \odot \left( U \, \mathrm{diag}(g) \, U^{H} z_d \right)
$$

Strong channel directions are kept and weak ones are suppressed. At low SNR, $\sigma^2/p$ is larger, so the filter smooths more. The final factor $r^{*}$ restores the removed phase.

### 5.4 Consistency check

Before any comparison, each SlimNet checkpoint is re-evaluated on its own session. The test score must match the stored score within 0.05 dB. For adapted models, the validation loss must also match within 1%. This confirms that the data settings are the same as during training.

### 5.5 Metric

All methods use the noise-corrected NMSE of Step 4 (section 4.6). Each is scored against the reference of the **test** session, overall and per SNR bin.

### 5.6 Averaging over seeds

Let $E(a, b)$ be the NMSE in dB for training seed $a$ and adaptation seed $b$. The adaptation seeds are averaged first:

$$
\bar{E}(a) = \frac{1}{3} \sum_{b=1}^{3} E(a, b)
$$

The result is reported as the mean and sample standard deviation of $\bar{E}(a)$ over the three training seeds. LS and LMMSE are deterministic, so they have a single value.

### 5.7 Cross-session measures

For a test session $t$, let $t'$ be the other session. All values are in dB and are computed per training seed.

$$
G_{\text{same}} = \text{NMSE}_{\text{zero-shot}}(t) - \text{NMSE}_{\text{adapted on } t}(t)
$$

$$
G_{\text{cross}} = \text{NMSE}_{\text{zero-shot}}(t) - \text{NMSE}_{\text{adapted on } t'}(t)
$$

$$
\Delta = \text{NMSE}_{\text{adapted on } t'}(t) - \text{NMSE}_{\text{adapted on } t}(t)
$$

| Measure | Positive value means |
| --- | --- |
| $G_{\text{same}}$ | adaptation helps on its own session |
| $G_{\text{cross}}$ | adaptation from the other session still helps |
| $\Delta$ (cross-session penalty) | cross-session is worse than same-session |

### 5.8 Fairness of the comparison

- LMMSE and the adapted SlimNet use the same $n$ adaptation frames. SlimNet also uses the validation frames to select its checkpoint.
- LMMSE receives the noise variance explicitly. SlimNet does not.
- LMMSE uses correlation across frequency only. SlimNet also looks across neighbouring antennas.
- The LMMSE covariance comes from noisy measurements, so this is a practical baseline, not an ideal LMMSE.

## Step 6: Cross-user transfer test (D1)

### 6.1 Objective

Step 4 adapts and tests on the same set of users. Step 6 asks whether the adaptation also helps users whose data was **never used** for adaptation. This experiment uses D1 only.

### 6.2 What is kept from Step 4

The signal processing, activity mask, leave-one-out reference, SlimNet, derotation, loss and optimiser are unchanged. The frame split also stays the same:

| Set | Frames | Users |
| --- | --- | --- |
| Adaptation | 0–49 | adaptation users |
| Validation | 130–149 | adaptation users |
| Test | 150–299 | test users |

Only the choice of users changes. Data from unseen users therefore influences neither the weight updates nor the checkpoint selection.

### 6.3 User splits

The 7 users are indexed 0–6. Two ways of dividing them are used: a consecutive split (0–3 and 4–6) and a mixed split ($H_1 = \{0,2,5,6\}$, $H_2 = \{1,3,4\}$). The mixed split checks that the conclusions do not depend on one particular grouping.

| Split | Adaptation users | Test users | Type |
| --- | --- | --- | --- |
| A | 0, 1, 2, 3 | 4, 5, 6 | other users |
| B | 4, 5, 6 | 0, 1, 2, 3 | other users |
| C | 0, 1, 2, 3 | 0, 1, 2, 3 | same users |
| D | 4, 5, 6 | 4, 5, 6 | same users |
| E | $H_1$ | $H_2$ | other users |
| F | $H_2$ | $H_1$ | other users |
| G | $H_1$ | $H_1$ | same users |
| H | $H_2$ | $H_2$ | same users |

Results are compared only between splits with **identical test users**:

| Test users | Other-user adaptation | Same-user adaptation |
| --- | --- | --- |
| 4, 5, 6 | A | D |
| 0, 1, 2, 3 | B | C |
| $H_2$ | E | H |
| $H_1$ | F | G |

This matters because some users are harder to estimate than others. Comparing different test groups would mix user difficulty with transfer ability.

### 6.4 Training runs

Each split starts from each of the 3 pretrained checkpoints (training seeds) and is adapted with 1 adaptation seed. This gives 8 × 3 × 1 = 24 runs.

As a sanity check, the zero-shot score on all 7 users is first compared with the values from the earlier SlimNet notebooks.

### 6.5 Metrics

For every split, LS, the zero-shot SlimNet and the adapted SlimNet are scored on the same test samples, using the noise-corrected NMSE of Step 4 (section 4.6).

#### Adaptation gain

For split $S$ and training seed $a$:

$$
G_S(a) = \text{NMSE}_{\text{zero-shot}}(a) - \text{NMSE}_{\text{adapted},S}(a)
$$

Both terms are in dB. A positive gain means adaptation reduced the error.

#### Transfer fraction

For a pair of splits with the same test users:

$$
\tau(a) = \frac{G_{\text{other}}(a)}{G_{\text{same}}(a)}
$$

| Value of $\tau$ | Meaning |
| --- | --- |
| close to 1 | unseen users benefit about as much as users used for adaptation |
| between 0 and 1 | part of the gain carries over |
| 0 or below | adaptation does not help, or harms, unseen users |

$\tau$ is a ratio of gains in dB, not of linear error powers. It is meaningful only when $G_{\text{same}}$ is clearly positive.

Gains and $\tau$ are computed for each training seed, then reported as mean ± sample standard deviation over the 3 seeds.

### 6.6 Limitations

- All users come from one recording, so this tests transfer to new users, not to a new environment or session.
- The user groups differ in size (3 or 4). In the consecutive split, "other" and "same" adaptation therefore use different numbers of users and samples.
- With one adaptation seed, the variation due to batch sampling is not measured.


## Step 7: Uplink BER evaluation

### 7.1 Objective

NMSE measures how close a channel estimate is to a noisy reference. Step 7 asks whether a better estimate also gives fewer **bit errors** on real uplink data.

The receiver is the same for every method. **Only the channel estimate changes.** The evaluation is run once on D1 and once on D2. 

### 7.2 Data

| Item | Setting |
| --- | --- |
| Users transmitting | 7, simultaneously |
| Base-station antennas | 64 |
| Modulation | QPSK |
| Active subcarriers | 52 (48 data, 4 pilot tones) |
| OFDM symbols per uplink slot | 10 |
| Bits per user per frame | 2 × 48 × 10 = 960 |

- **Valid frames:** frames where the pilot RMS of every user exceeds 100 (in raw sample units).
- **Test frames:** all valid frames from the session's first frame + 150 onwards. This extends beyond the 150-frame NMSE test set of Step 4.
- **Transmitted bits:** both sessions use the same 7 transmit files. The bits are used only to count errors.

### 7.3 Receiver

#### Timing and demodulation

For each user's pilot slot, the symbol start is found by correlating with the long training symbol (LTS). The median start over the 7 users is used for the frame. Each FFT window starts 4 samples inside the cyclic prefix, as a safety margin against timing error.

#### Noise whitening

The noise variance $\sigma_a^2$ of each antenna is estimated from pilots only, using the difference between neighbouring repetitions after removing their common phase. Received data and channel estimates of antenna $a$ are divided by $\sigma_a$:

$$
\tilde{y}_a = \frac{y_a}{\sigma_a}, \qquad \tilde{h}_{a,k} = \frac{\hat{h}_{a,k}}{\sigma_a}
$$

Noisier antennas therefore receive less weight.

#### Zero-forcing detection

On each subcarrier, $\tilde{H}$ is the $M \times 7$ matrix of channel estimates, where $M$ is the number of antennas used:

$$
\hat{x} = \left( \tilde{H}^{H} \tilde{H} + 10^{-9} I \right)^{-1} \tilde{H}^{H} \tilde{y}
$$

Zero forcing removes the interference between users. Errors in the channel estimate leave some interference behind, which raises the BER.

#### Phase correction and decision

A common phase error remains in each symbol. It is estimated for each user from the 4 known pilot tones and removed from the data tones:

$$
\psi_k = \angle \sum_{m \in \text{pilot tones}} \hat{x}_k[m] \, x_k^{*}[m]
$$

$$
\bar{x}_k[m] = \hat{x}_k[m] \, e^{-j\psi_k}
$$

The signs of the real and imaginary parts give the two QPSK bits.

### 7.4 Channel estimators compared

| Method | Pilot repetitions | Covariance or weights from |
| --- | --- | --- |
| LS (10 rep) | all 10, averaged | none |
| LS (1 rep) | 1 | none |
| LMMSE, frequency domain | 1 | adaptation frames of the tested session, per user |
| LMMSE, ramp-compensated | 1 | adaptation frames of D1 or D2 |
| SlimNet zero-shot | 1 | pretraining (3 models) |
| SlimNet adapted on D1 or D2 | 1 | Step 4 (9 models each) |

Single-repetition methods are run separately on repetitions 0, 4 and 9, and their error rates are averaged. LS (10 rep) shows what is gained by using ten times more pilot energy.

The LS estimate is $\hat{h}[m] = Y[m] / X[m]$.

#### Frequency-domain LMMSE

A separate covariance $C_k$ is estimated for each user $k$ from 10-repetition LS estimates, with the noise part removed. The filter is:

$$
\hat{h}_{\text{LMMSE}} = C_k \left( C_k + C_n \right)^{-1} \hat{h}_{\text{LS}}
$$

$C_n$ is the noise covariance of a single-repetition LS estimate. This version does **not** correct the timing-related phase ramp.

#### Ramp-compensated LMMSE

This is the derotation + LMMSE method of Step 5 (section 5.3): remove the phase ramp, filter, then restore it. One covariance is shared by all users and antennas. One difference from Step 5 is that the covariance here comes from **10-repetition averaged LS estimates**, not from leave-one-out references.

### 7.5 Antenna sweep

The detector is evaluated with 8, 16, 32 and 64 antennas, evenly spaced across the array. Fewer antennas make detection of 7 users harder.

Channel estimation is always done on all 64 antennas first. The sweep limits only the antennas used by the **detector**.

### 7.6 Metrics

#### Bit error rate

$$
\text{BER} = \frac{\text{number of wrong bits}}{\text{frames} \times 7 \times 960}
$$

For single-repetition methods it is also averaged over the 3 repetitions. For SlimNet it is averaged over all models in the group.

#### Variation across training seeds

The adaptation seeds are averaged within each training seed. The sample standard deviation is then taken across the 3 training seeds.

#### BER ratio and confidence interval

Each method is compared with a reference, either LS (1 rep) or SlimNet zero-shot:

$$
\rho = \frac{\sum_{f} e_{\text{method}}(f)}{\sum_{f} e_{\text{ref}}(f)}
$$

Here $e(f)$ is the BER in test frame $f$. A ratio **below 1** means the method is better than the reference.

A 95% confidence interval is obtained by bootstrap: the test frames are resampled with replacement 2000 times. Both methods use the same resampled frames, so the comparison is paired. If the interval excludes 1, the difference is unlikely to be due to the choice of frames.

### 7.7 Limitations

- Neighbouring frames are correlated, so resampling single frames may give intervals that are too narrow.
- The bootstrap covers variation between frames only, not between training seeds.
- With fewer than 64 detector antennas, the estimators still use information from all 64.
- The noise variance is estimated from pilots across the session, including test frames. No data bits are used for it.
