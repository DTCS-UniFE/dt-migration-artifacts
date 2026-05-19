# Experiments

This folder contains the scripts used to run the experiments and plot the collected data.
These component can be run with Python.

## Python run

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Run the component with:

```bash
python3 <script_to_run.py>
```

Replace the `<script_to_run.py>` with the Python file of the script to run.


## Scripts

- downtime_tmt_boxplots.py: creates boxplots for downtime and total migration time.
- plot_charts_and_tables.py: creates charts and table data for a migration experiment.
- resource_usage_graph.py: creates charts for CPU and network usage.
- resource_usage.py: creates table data for CPU and network usage.
- test_migration.py: triggers a migration experiment and collects Prometheus data.

## Invocation examples
### downtime_tmt_boxplots.py

```bash
python3 downtime_tmt_boxplots.py
```

### plot_charts_and_tables.py

```bash
python3 plot_charts_and_tables.py \
  --csv ./out/storage-rebinding/100_migration_test_20260329T130730Z.csv \
  --outdir ./out/storage-rebinding/plots \
  --method storage-rebinding
```

### resource_usage_graph.py

```bash
python3 resource_usage_graph.py --outdir out/resource_usage
```

### resource_usage.py

```bash
python3 resource_usage.py ./out/storage-rebinding/100_migration_test_20260329T130730Z.csv storage-rebinding --outdir out/storage-rebinding/plots
```

### test_migration.py
```bash
export ITERATIONS=100
python3 test_migration.py
```