
Our codes:
* `rnn-training\02_public_datasets\code\szenvedeseink_silverbox.py`
* `rnn-training\02_public_datasets\code\szenvedeseink_silverbox_stat.py`
* `rnn-training\02_public_datasets\code\szenvedeseink_WH.py`
* `rnn-training\02_public_datasets\code\szenvedeseink_WH_stat.py`

1. `szenvedeseink_silverbox.py` and `szenvedeseink_WH.py` are very similar
* We used these to run the tests with various parameters.
* In the first for loop, you can select which dataset you want to run it on. `for benchmark_mode in range(0,2):`
* In the second for loop, you can select which train mode do you want to run (TBPTT stateless, TBPTT stateful, BPTT) `for train_mode in range(0,1):`
* You can specify the number of experiments and the corresponding sequence lengths by modifying `timesteps_per_sequence_N_list`. Each entry represents one experiment and defines its sequence length (`N`)
* The `m_values` list defines the burn-in length (`m`) for each experiment. Each value corresponds to an entry in `timesteps_per_sequence_N_list`. Both lists must have the same number of elements. Only for stateless train mode
* for example:
```python
timesteps_per_sequence_N_list = [100, 200, 500, 1000]
m_values = [94, 94, 94, 94]
# It runs 4 experiments in stateless mode, using sequence lengths of 100, 200, 500, and 1000, with a burn-in length of 94 for each experiment.
```

2. `szenvedeseink_silverbox_stat.py` and `szenvedeseink_WH_stat.py`
* We used these codes, to show the results
* You can find our results in the `rnn-training\02_public_datasets\code\results` folder, every file that contains the word `szenvedes` in its name belongs to us.

      
  
