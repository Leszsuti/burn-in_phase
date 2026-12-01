import pandas as pd

df = pd.read_csv("./results/results_silverbox_h8_szenvedes_2.csv")

#print(df.columns)

print()
print("tests for table 1, silverbox")
print(df[['timesteps_per_sequence_N',' m', ' mse_train_x100', ' mse_val_x100', ' mse_test_x100', ' training_type',' time_training']])

print()
print("tests for different m")
df2 = pd.read_csv("./results/results_silverbox_h8_szenvedes.csv")
df2[['mse_train_scaled', 'mse_val_scaled', 'mse_test_scaled']] *= 100
print(df2[['timesteps_per_sequence_N','m', 'mse_train_scaled', 'mse_val_scaled', 'mse_test_scaled', 'training_type','time_training']])

df3 = pd.read_csv("./results/results_silverbox_h8_szenvedes_6.csv")
print()
print("tests for different m, silverbox")
print(df3[['timesteps_per_sequence_N','m', 'mse_train_x100', 'mse_val_x100', 'mse_test_x100', 'training_type','time_training']])


