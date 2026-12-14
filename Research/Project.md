# Quantized CNN-aided CSI Estimation 

*Working title:* **Label-free adaptation of a simulation-trained CNN channel estimator to real massive-MIMO measurements, with INT8 deployment**


---

## Related work (positioning, to be rechecked before submission)

Masked-autoencoder channel foundation models (CSI-MAE, WiFo, WiMAE/PilotWiMAE), self-supervised online adaptation of neural estimators (ChannelMAE), site-specific fine-tuning of neural receivers on real 5G NR data (ETH), post-training quantization of neural receivers, and Noise2Noise-style label-free training are all established. The contribution here is the measured sim-to-real study with identified hardware impairments, the comparison of bridging strategies (hardware-aware training, calibration, label-free adaptation) against a fair classical baseline, and the INT8 and complexity results — not a new loss function.


## Refrences

### A. Deep learning channel estimation

[1] M. Soltani, V. Pourahmadi, A. Mirzaei and H. Sheikhzadeh, "Deep Learning-Based Channel Estimation," in *IEEE Communications Letters*, vol. 23, no. 4, pp. 652-655, April 2019, doi: 10.1109/LCOMM.2019.2898944.

[2] A. M. Elbir, K. V. Mishra, M. R. B. Shankar and B. Ottersten, "A Family of Deep Learning Architectures for Channel Estimation and Hybrid Beamforming in Multi-Carrier mm-Wave Massive MIMO," in IEEE Transactions on Cognitive Communications and Networking, vol. 8, no. 2, pp. 642-656, June 2022, doi: 10.1109/TCCN.2021.3132609.

[3]P. Dong, H. Zhang, G. Y. Li, I. S. Gaspar and N. NaderiAlizadeh, "Deep CNN-Based Channel Estimation for mmWave Massive MIMO Systems," in *IEEE Journal of Selected Topics in Signal Processing*, vol. 13, no. 5, pp. 989-1000, Sept. 2019, doi: 10.1109/JSTSP.2019.2925975.

[4] H. He, C. -K. Wen, S. Jin and G. Y. Li, "Deep Learning-Based Channel Estimation for Beamspace mmWave Massive MIMO Systems," in *IEEE Wireless Communications Letters*, vol. 7, no. 5, pp. 852-855, Oct. 2018, doi: 10.1109/LWC.2018.2832128.

[5] H. Ye, G. Y. Li and B. -H. Juang, "Power of Deep Learning for Channel Estimation and Signal Detection in OFDM Systems," in *IEEE Wireless Communications Letters*, vol. 7, no. 1, pp. 114-117, Feb. 2018, doi: 10.1109/LWC.2017.2757490.

[6] W. Ma, C. Qi, Z. Zhang and J. Cheng, "Sparse Channel Estimation and Hybrid Precoding Using Deep Learning for Millimeter Wave Massive MIMO," in *IEEE Transactions on Communications*, vol. 68, no. 5, pp. 2838-2849, May 2020, doi: 10.1109/TCOMM.2020.2974457.

[7] J. Gao, M. Hu, C. Zhong, G. Y. Li and Z. Zhang, "An Attention-Aided Deep Learning Framework for Massive MIMO Channel Estimation," in *IEEE Transactions on Wireless Communications*, vol. 21, no. 3, pp. 1823-1835, March 2022, doi: 10.1109/TWC.2021.3107452.

[8] L. Li, H. Chen, H. -H. Chang and L. Liu, "Deep Residual Learning Meets OFDM Channel Estimation," in *IEEE Wireless Communications Letters*, vol. 9, no. 5, pp. 615-618, May 2020, doi: 10.1109/LWC.2019.2962796.

[9] D. Luan and J. Thompson, "Channelformer: Attention based neural solution for wireless channel estimation and effective online training," arXiv:2302.04368, 2023.

### B. Channel foundation models and masked autoencoders

[10] J. Jiang, X. Ruan, and S. Xu, "CSI-MAE: A masked autoencoder-based channel foundation model," arXiv:2601.03789, 2026.

[11] B. Liu, S. Gao, X. Liu, X. Cheng, and L. Yang, "WiFo: Wireless foundation model for channel prediction," arXiv:2412.08908, 2024.

[12] B. Guler, G. Geraci, and H. Jafarkhani, "A multi-task foundation model for wireless channel representation using contrastive and masked autoencoder learning," arXiv:2505.09160, 2025.

[13] B. Guler, G. Geraci, and H. Jafarkhani, "PilotWiMAE: Pilot-native representation learning for wireless channels," arXiv:2605.22856, 2026.

[14] K. He, X. Chen, S. Xie, Y. Li, P. Dollár and R. Girshick, "Masked Autoencoders Are Scalable Vision Learners," *2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, New Orleans, LA, USA, 2022, pp. 15979-15988, doi: 10.1109/CVPR52688.2022.01553.

### C. Online adaptation and site-specific fine-tuning

[15] T. Wang, Y. Huang and X. Wang, "ChannelMAE: Self-Supervised Learning Assisted Online Adaptation of Neural Channel Estimators," *IEEE INFOCOM 2026 - IEEE Conference on Computer Communications*, Tokyo, Japan, 2026, pp. 1-10, doi: 10.1109/INFOCOM59046.2026.11571223.

[16] N. B. Baytekin, R. Wiesmayr, S. Cammerer, C. Dick, and C. Studer, "Site-specific finetuning of neural receivers with real-world 5G NR measurements," arXiv:2603.09644, 2026.

[17] R. Wiesmayr, N. B. Baytekin, C. Dick, and C. Studer, "On the impact of site-specific training for a real-world 5G NR system," arXiv:2609.04004, 2026.

[18] R. Wiesmayr, S. Cammerer, F. Aït Aoudia, J. Hoydis, J. Zakrzewski, and A. Keller, "Design of a standard-compliant real-time neural receiver for 5G NR," arXiv:2409.02912, 2024.

[19] M. Obeed and M. Jian, "Learning during detection: Continual learning for neural OFDM receivers via DMRS," arXiv:2602.20361, 2026.

[20] S. Ha, I. Lee, S. Jeon, and Y.-S. Jeon, "Online data generation for MIMO-OFDM channel denoising: Transfer learning vs. meta learning," arXiv:2508.09751, 2025.

### D. Label-free and noisy-target training

[21] J. Lehtinen, J. Munkberg, J. Hasselgren, S. Laine, T. Karras, M. Aittala, and T. Aila, “Noise2Noise: Learning image restoration without clean data,” in *Proceedings of the 35th International Conference on Machine Learning*, *Proceedings of Machine Learning Research*, vol. 80, pp. 2965–2974, 2018.

[22] R. Luostari, D. Korpi, O. Tirkkonen, and H. Holma, "Input-correlated supervision noise limits the benefits of OTA training for learned receivers," 2026. arXiv:2608.12918.

[23] T. Ha, H. Kim, and J. Park, "Attention-aided MMSE with ridge denoising: How to train under noisy channel samples," arXiv:2608.15945, 2026.

[24] Z. Gao, W. Yi, F. Benkhelifa and A. Nallanathan, "Fast Online Channel Estimation in Massive MIMO: A Zero-Shot Self-Supervised Approach," in *IEEE Transactions on Wireless Communications*, vol. 25, pp. 21056-21072, 2026, doi: 10.1109/TWC.2026.3717451.

### E. Neural receivers and quantization

[25] M. Honkala, D. Korpi, and J. M. J. Huttunen, “DeepRx: Fully convolutional deep learning receiver,” *IEEE Transactions on Wireless Communications*, vol. 20, no. 6, pp. 3925–3940, Jun. 2021. DOI: 10.1109/TWC.2021.3054520.

[26]B. Jacob, S. Kligys, B. Chen, M. Zhu, M. Tang, A. Howard, H. Adam, and D. Kalenichenko, “Quantization and training of neural networks for efficient integer-arithmetic-only inference,” in *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2018, pp. 2704–2713. DOI: 10.1109/CVPR.2018.00286.

[27] M. Nagel, M. Fournarakis, R. A. Amjad, Y. Bondarenko, M. van Baalen, and T. Blankevoort, “A white paper on neural network quantization,” *arXiv preprint* arXiv:2106.08295, 2021.

[28] S. S. Yellapragada, E. Ollila, and M. Costa, “Efficient deep neural receiver with post-training quantization,” in *Proceedings of the 59th Asilomar Conference on Signals, Systems, and Computers*, 2025, pp. 94–98. DOI: 10.1109/IEEECONF67917.2025.11443709.

[29] S. S. Yellapragada, E. Ollila, and M. Costa, “Efficient quantization-aware neural receivers: Beyond post-training quantization,” in *Proceedings of the IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026, pp. 21611–21615. DOI: 10.1109/ICASSP55912.2026.11462266.

### F. Classical baseline and hardware impairments

[30]J.-J. van de Beek, O. Edfors, M. Sandell, S. K. Wilson, and P. O. Börjesson, “On channel estimation in OFDM systems,” in *Proceedings of the IEEE Vehicular Technology Conference (VTC)*, vol. 2, 1995, pp. 815–819. DOI: 10.1109/VETEC.1995.504981.

[31]O. Edfors, M. Sandell, J.-J. van de Beek, S. K. Wilson, and P. O. Börjesson, “OFDM channel estimation by singular value decomposition,” *IEEE Transactions on Communications*, vol. 47, no. 7, pp. 931–939, Jul. 1998. DOI: 10.1109/26.701321.

[32]E. Björnson, J. Hoydis, M. Kountouris, and M. Debbah, “Massive MIMO systems with non-ideal hardware: Energy efficiency, estimation, and capacity limits,” *IEEE Transactions on Information Theory*, vol. 60, no. 11, pp. 7112–7139, Nov. 2014. DOI: 10.1109/TIT.2014.2354403.

[33] T. C. W. Schenk, *RF Imperfections in High-Rate Wireless Systems: Impact and Digital Compensation*. Dordrecht, The Netherlands: Springer, 2008. DOI: 10.1007/978-1-4020-6903-1.

### G. Testbed and simulation

[34] R. Doost-Mohammady *et al*., "RENEW: Programmable and Observable Massive MIMO Networks," *2018 52nd Asilomar Conference on Signals, Systems, and Computers*, Pacific Grove, CA, USA, 2018, pp. 1654-1658, doi: 10.1109/ACSSC.2018.8645391.

[35] Q. An, S. Segarra, C. Dick, A. Sabharwal, and R. Doost-Mohammady, “A deep reinforcement learning-based resource scheduler for massive MIMO networks,” *IEEE Transactions on Machine Learning in Communications and Networking*, vol. 1, pp. 242–257, 2023. DOI: 10.1109/TMLCN.2023.3313988.

\[36] DeepMIMO, "I3 2.4 GHz scenario." \[Online]. Available: [https://www.deepmimo.net/scenarios/v2/i3](https://www.deepmimo.net/scenarios/v2/i3)

### H. Network building blocks and statistics

[37] A. G. Howard, M. Zhu, B. Chen, D. Kalenichenko, W. Wang, T. Weyand, M. Andreetto, and H. Adam, “MobileNets: Efficient convolutional neural networks for mobile vision applications,” *arXiv preprint* arXiv:1704.04861, 2017.

[38] S. Ioffe and C. Szegedy, “Batch normalization: Accelerating deep network training by reducing internal covariate shift,” in *Proceedings of the 32nd International Conference on Machine Learning*, *Proceedings of Machine Learning Research*, vol. 37, pp. 448–456, 2015.

[39] K. He, X. Zhang, S. Ren, and J. Sun, “Deep residual learning for image recognition,” in *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2016, pp. 770–778. DOI: 10.1109/CVPR.2016.90.

[40] I. Loshchilov and F. Hutter, “Decoupled weight decay regularization,” in *Proceedings of the International Conference on Learning Representations (ICLR)*, 2019.

[41] B. Efron, “Bootstrap methods: Another look at the jackknife,” *The Annals of Statistics*, vol. 7, no. 1, pp. 1–26, Jan. 1979. DOI: 10.1214/aos/1176344552.

### I. Textbooks

\[42] D. Tse and P. Viswanath, *Fundamentals of Wireless Communication*. Cambridge, U.K.: Cambridge University Press, 2005. ISBN: 978-0-521-84527-4. DOI: 10.1017/CBO9780511807213.

\[43] T. S. Rappaport, *Wireless Communications: Principles and Practice*, 2nd ed. Upper Saddle River, NJ: Prentice Hall, 2002. ISBN: 978-0-13-042232-3.


