# SlimNet: Lightweight Domain-Adaptive CSI Estimation for Massive MIMO

A complete implementation of a lightweight deep-learning framework for Channel State Information (CSI) estimation in Massive MIMO systems, focusing on **synthetic-to-real domain adaptation, computational efficiency, and GPU inference optimization**.

The framework uses synthetic CSI generated from DeepMIMO for model development and pretraining, followed by evaluation and self-supervised domain adaptation using real-world measurements from the Rice University RENEW Massive MIMO dataset.

## Project Overview

Accurate CSI estimation is essential for reliable communication in Massive MIMO systems. Although synthetic channel datasets provide convenient ground-truth CSI for training, real-world measurements introduce domain differences that can affect model generalization.

This project investigates a lightweight neural network-based CSI estimation framework that addresses the synthetic-to-real domain gap while maintaining low model complexity and efficient inference.

The complete pipeline covers:

1. Synthetic channel generation using DeepMIMO.
2. CSI preprocessing and dataset preparation.
3. Conventional LS and LMMSE channel estimation baselines.
4. SlimNet architecture development and synthetic pretraining.
5. Zero-shot evaluation on real-world RENEW measurements.
6. Leave-One-Out Self-Supervised Domain Adaptation.
7. NMSE and BER performance benchmarking.
8. Computational complexity analysis.
9. GPU inference optimization and latency benchmarking.

## Datasets

### 1. DeepMIMO – Synthetic Dataset

DeepMIMO provides ray-tracing-based channel data used to generate synthetic CSI with known ground truth.

- Scenario: I3_2p4
- BS antennas: 64
- OFDM FFT size: 64
- Active subcarriers: 52
- Channel representation: Complex-valued CSI
- Ground-truth format: NumPy arrays

The generated channel data is processed into a consistent representation suitable for neural network training.

Scenario information: [DeepMIMO I3 Scenario](https://deepmimo.net/scenarios/v2/i3)

### 2. RENEW – Real-World Dataset

The RENEW Indoor Mobile Massive MIMO dataset, provided by Rice University, is used to evaluate the framework under real-world propagation and hardware conditions.

Measurement configuration:

- Base station antennas: 64
- SDR clients: 7
- Carrier frequency: 3.6 GHz
- FFT size: 64
- Cyclic prefix: 16 samples
- Occupied subcarriers: 52
- Pilot waveform: IEEE 802.11 Long Training Sequence (LTS)
- Data format: HDF5

The raw IQ measurements are processed to obtain frequency-domain CSI for channel estimation and evaluation.

**Note:** The datasets are obtained separately and are not included in this repository. The RENEW dataset can be requested through Rice University's official dataset access procedure.

## Methodology

### Conventional Channel Estimation

The framework implements conventional channel estimation methods for benchmarking:

- Least Squares (LS)
- Linear Minimum Mean Square Error (LMMSE)
- Phase-compensated LMMSE (RC-LMMSE)

These methods provide reference performance against which the proposed neural network is evaluated.

### SlimNet Architecture

SlimNet is a lightweight convolutional neural network designed for complex-valued CSI estimation in Massive MIMO systems. It exploits spatial and frequency-domain correlations while maintaining low computational complexity.

**Architecture components:**

1. **Input:** Complex CSI represented as two channels (real and imaginary), with dimensions `(B, 2, 64, 52)`.

2. **Phase Compensation:** Compensates for timing-induced phase slopes across subcarriers and antenna-dependent phase offsets before neural network processing.

3. **Feature Extraction:** A 1 × 1 convolution projects the input into a 16-channel feature space.

4. **Lightweight Convolutional Blocks:** Three TinyBlocks employ depthwise frequency-domain (1 × 5) and antenna-domain (3 × 1) convolutions, dilation, and pointwise feature mixing to capture CSI correlations efficiently.

5. **Residual Reconstruction:** A final convolution predicts CSI corrections, which are combined with the compensated input through a global residual connection. The estimated CSI is then transformed back to the original phase reference.

**Key characteristics:**

- 11 convolutional layers.
- Only 1,330 trainable parameters.
- 16 feature channels.
- Local and global residual connections.
- No fully connected layers.
- Designed for computational efficiency and low-latency inference.

### Synthetic-to-Real Domain Adaptation

The central objective is to investigate how a model pretrained using synthetic DeepMIMO channels generalizes to real-world RENEW measurements.

The evaluation includes:

- Synthetic-domain pretraining.
- Zero-shot real-world evaluation.
- Leave-One-Out Self-Supervised Adaptation using repeated pilot measurements.
- Adapted model evaluation on real-world measurements.
- Cross-domain performance comparison.

The self-supervised adaptation framework exploits repeated pilot observations without requiring clean real-world channel ground-truth labels. One pilot repetition is used as the network input, while the remaining repetitions provide a reference for adaptation.

A noise-corrected NMSE objective is employed to account for noise in the reference measurements.

### Performance Evaluation

The framework evaluates channel estimation performance using:

- Normalized Mean Squared Error (NMSE).
- Zero-Forcing (ZF) Bit Error Rate (BER).
- Cross-domain generalization.
- Performance across different user channels and antenna configurations.

The evaluation compares conventional estimators, zero-shot SlimNet, and self-supervised adapted SlimNet under real-world measurement conditions.

## Computational Complexity and GPU Latency

The computational efficiency of SlimNet is investigated through model complexity analysis and GPU inference benchmarking.

### Complexity Analysis

The analysis includes:

- Trainable parameter count.
- Floating-point operations (FLOPs).
- Convolutional architecture complexity.
- Computational cost relative to conventional estimation methods.

### GPU Latency Benchmarking

GPU inference latency is evaluated using an NVIDIA Tesla T4 GPU.

Two implementations are compared:

1. **Baseline:** Eager PyTorch execution.
2. **Optimized:** Preallocated buffers, pinned memory, Triton-based preprocessing and postprocessing, and CUDA Graph replay.

The optimized SlimNet implementation includes batch-normalization folding into the 1 × 1 convolutions and a Triton-based CNN implementation. FFT processing uses `torch.fft`, while LMMSE matrix operations use cuBLAS.

End-to-end latency is measured from complex time-domain input samples of dimensions `(B, 64, 80)` to frequency-domain channel estimates of dimensions `(B, 64, 52)`. This includes data transfers, cyclic-prefix removal, FFT processing, and channel estimation.

**Benchmarking configuration:**

- GPU: NVIDIA Tesla T4
- Software: PyTorch, CUDA, and Triton
- Precision: FP32 (complex64 input)
- Batch sizes: 1 and 16
- Initial warm-up and GPU soak period.
- Multiple randomized measurement rounds.
- Median and 95th-percentile latency.
- Bootstrap confidence intervals for paired median latency differences.

Batch-one SlimNet and RC-LMMSE measurements are interleaved to enable paired comparisons. Synthetic inputs and covariance matrices are used for benchmarking because their numerical values do not affect computational cost.

## Experimental Benchmarking

The repository includes experiments comparing the following methods:

| Method | Evaluation |
|---|---|
| LS | Conventional estimation baseline |
| LMMSE | Statistical estimation baseline |
| RC-LMMSE | Phase-compensated statistical baseline |
| SlimNet (Zero-shot) | Synthetic-to-real generalization |
| SlimNet (Adapted) | Self-supervised domain adaptation |

Performance is analyzed using NMSE, BER, computational complexity, and GPU inference latency.

## Research Scope

This project explores the feasibility of transferring lightweight CSI estimation models from synthetic ray-tracing environments to real-world Massive MIMO measurements.

The main research contributions are centered on three aspects:

1. **Generalization:** Evaluating the performance gap between synthetic training data and real-world measurements.
2. **Adaptation:** Improving cross-domain CSI estimation through label-free self-supervised adaptation.
3. **Efficiency:** Reducing model complexity and inference latency through lightweight architecture design and GPU execution optimization.

## Acknowledgements

- [DeepMIMO](https://deepmimo.net/) – Synthetic wireless channel dataset and ray-tracing framework.
- [RENEW, Rice University](https://renew-wireless.org/dataset-indoor-channel.html) – Real-world Massive MIMO research platform and measurement dataset.
