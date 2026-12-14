# SlimNet: Lightweight Domain-Adaptive CSI Estimation for Massive MIMO

A complete end-to-end implementation of a lightweight deep-learning framework for Channel State Information (CSI) estimation in Massive MIMO systems, focusing on **synthetic-to-real domain adaptation, computational efficiency, and practical deployment**.

The framework uses synthetic CSI generated from DeepMIMO for model development and training, followed by evaluation and domain adaptation using real-world measurements from the Rice University RENEW Massive MIMO dataset.

## Project Overview

Accurate CSI estimation is essential for reliable communication in Massive MIMO systems. Although synthetic channel datasets provide convenient ground-truth CSI for training, real-world measurements introduce domain differences that can affect model generalization.

This project investigates a lightweight neural network-based CSI estimation framework that bridges this synthetic-to-real gap while maintaining low computational complexity and practical inference latency.

The complete pipeline covers:

1. Synthetic channel generation using DeepMIMO.
2. CSI preprocessing and dataset preparation.
3. Conventional LS and LMMSE channel estimation baselines.
4. SlimNet architecture development and training.
5. Zero-shot evaluation on real-world RENEW measurements.
6. Domain adaptation and cross-domain performance evaluation.
7. NMSE and BER performance benchmarking.
8. Model optimization using INT8 quantization.
9. Computational complexity and inference latency analysis.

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

### 2. RENEW – Real-World Dataset

The RENEW Indoor Mobile Massive MIMO dataset, provided by Rice University, is used to evaluate the framework under real-world propagation conditions.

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

**Note:** The datasets are obtained separately and are not included in this repository.

## Methodology

### Conventional Channel Estimation

The framework implements conventional channel estimation methods for benchmarking:

- Least Squares (LS)
- Linear Minimum Mean Square Error (LMMSE)

These methods provide reference performance against which the proposed neural network is evaluated.

### SlimNet Architecture

SlimNet is a lightweight convolutional neural network designed for complex-valued CSI estimation in Massive MIMO systems. It exploits spatial and frequency-domain correlations while maintaining low computational complexity.

**Architecture components:**

1. **Input:** Complex CSI represented as two channels (real and imaginary), with dimensions `(B, 2, 64, 52)`.

2. **Phase Derotation:** Compensates for common phase offset and phase slope to provide phase-aligned CSI features.

3. **Feature Extraction:** A 1 × 1 convolution projects the input into a 16-channel feature space.

4. **Lightweight Convolutional Blocks:** Three TinyBlocks employ depthwise frequency-domain (1 × 5) and antenna-domain (3 × 1) convolutions, dilation, and pointwise feature mixing to capture CSI correlations efficiently.

5. **Residual Reconstruction:** A final convolution predicts CSI corrections, which are added to the phase-aligned input before inverse phase rotation.

**Key characteristics:**
- 11 convolutional layers.
- Only 1,330 trainable parameters.
- 16 feature channels.
- Local and global residual connections.
- No fully connected layers.
- Designed for efficient CPU inference and INT8 quantization.

The architecture balances CSI estimation accuracy, computational efficiency, and practical deployment.

### Synthetic-to-Real Domain Adaptation

The central objective is to investigate how a model trained using synthetic DeepMIMO channels can generalize to real-world RENEW measurements.

The evaluation includes:

- Synthetic-domain training.
- Zero-shot real-world evaluation.
- Domain-adapted model evaluation.
- Cross-domain performance comparison.

### Performance Evaluation

The framework evaluates channel estimation performance using:

- Normalized Mean Squared Error (NMSE).
- Bit Error Rate (BER).
- Cross-domain generalization.
- Performance across different user channels and antenna configurations.

### Model Optimization and Deployment

The trained SlimNet model is optimized for practical inference through INT8 quantization.

Deployment evaluation includes:

- Floating-point versus INT8 model comparison.
- Quantized model accuracy.
- Model size and computational requirements.
- FLOPs and parameter analysis.
- CPU inference latency benchmarking.
- ONNX Runtime execution.

The objective is to evaluate whether lightweight CSI estimation can be practically deployed on resource-constrained computing platforms.

## Experimental Benchmarking

The repository includes experiments comparing:

| Method | Evaluation |
|---|---|
| LS | Conventional baseline |
| LMMSE | Statistical estimation baseline |
| SlimNet (Zero-shot) | Synthetic-to-real generalization |
| SlimNet (Adapted) | Domain adaptation |
| SlimNet (INT8) | Quantized deployment |

Performance is analyzed using NMSE, BER, computational complexity, and inference latency.

## Research Scope

This project explores the feasibility of transferring CSI estimation models from synthetic ray-tracing environments to real-world Massive MIMO measurements.

The main focus is on three aspects:

1. **Generalization:** Evaluating the performance gap between synthetic training data and real-world measurements.
2. **Adaptation:** Improving cross-domain CSI estimation through domain adaptation.
3. **Efficiency:** Reducing computational requirements and inference latency through lightweight architecture design and INT8 quantization.

## Acknowledgements

- [DeepMIMO](https://deepmimo.net/) – Synthetic wireless channel dataset and ray-tracing framework.
- [RENEW](https://renew-wireless.org/) – Real-world Massive MIMO research platform and measurement dataset.
