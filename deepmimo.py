import DeepMIMOv3 as dm
import numpy as np

# ---------------------------------------------------------
# Load default parameters
# ---------------------------------------------------------
params = dm.default_params()

# Path to downloaded DeepMIMO scenarios
params['dataset_folder'] = "/home/smritik/Documents/Minor/scenarios"

# Indoor scenario
params['scenario'] = "I3_2p4"

# ---------------------------------------------------------
# Base Station Selection
# ---------------------------------------------------------
params['active_BS'] = np.array([1])

# ---------------------------------------------------------
# User Selection
# Use all users in the scenario
# ---------------------------------------------------------
params['user_rows'] = np.arange(1,1001)

# ---------------------------------------------------------
# Antenna Configuration (Match RENEW)
# ---------------------------------------------------------
params['bs_antenna']['shape'] = np.array([64, 1])

params['ue_antenna']['shape'] = np.array([1, 1])

params['bs_antenna']['spacing'] = 0.5
params['ue_antenna']['spacing'] = 0.5

# ---------------------------------------------------------
# OFDM Configuration
# ---------------------------------------------------------
params['OFDM_channels'] = 1

params['OFDM']['subcarriers'] = 64

# Generate all FFT bins
params['OFDM']['selected_subcarriers'] = np.arange(64)
params['OFDM']['bandwidth'] = 0.005
# ---------------------------------------------------------
# Multipath
# ---------------------------------------------------------
params['num_paths'] = 10

# ---------------------------------------------------------
# Generate dataset
# ---------------------------------------------------------
dataset = dm.generate_data(params)

print("Dataset generated.")

print(type(dataset))

print(len(dataset))
bs=dataset[0]
print(bs.keys())

H=bs['user']['channel']
print(H.shape)

H = np.squeeze(H, axis=1)
print(H.shape)

print(H.dtype)
print(np.iscomplexobj(H))

print(np.abs(H).min())
print(np.abs(H).max())

np.save(
    "/home/smritik/Documents/Minor/Data_deepmimo/deepmimo_ground_truth.npy",
    H
)
