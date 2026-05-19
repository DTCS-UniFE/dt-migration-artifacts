import matplotlib.pyplot as plt
import numpy as np
import argparse
from pathlib import Path

# Valori medi baseline e migrazione
migration_duration = {
    "DT API": {"total_migration_time_avg": 16.3, "downtime_avg": 0.25},
    "CRIU-based replication": {
        "total_migration_time_avg": 18.94,
        "downtime_avg": 18.88,
    },
    "Hot start": {"total_migration_time_avg": 104.79, "downtime_avg": 0.00},
    "Cold start": {"total_migration_time_avg": 5.28, "downtime_avg": 4.03},
    "Storage rebinding": {"total_migration_time_avg": 3.74, "downtime_avg": 2.68},
    "Distributed cache": {"total_migration_time_avg": 14.26, "downtime_avg": 0.00},
}


# CPU in cores
cpu_data = {
    "DT API": {"baseline": 0.97, "migration_avg": 1.53, "migration_peak": 1.94},
    "CRIU-based replication": {
        "baseline": 0.97,
        "migration_avg": 0.97,
        "migration_peak": 0.98,
    },
    "Hot start": {"baseline": 0.98, "migration_avg": 1.91, "migration_peak": 1.95},
    "Cold start": {"baseline": 0.97, "migration_avg": 0.97, "migration_peak": 0.98},
    "Storage rebinding": {
        "baseline": 0.97,
        "migration_avg": 0.98,
        "migration_peak": 0.98,
    },
    "Distributed cache": {
        "baseline": 0.96,
        "migration_avg": 1.64,
        "migration_peak": 1.91,
    },
}

# Network in KB/s
network_data = {
    "DT API": {"baseline": 5.09, "migration_avg": 22.18},
    "CRIU-based replication": {"baseline": 5.07, "migration_avg": 5.13},
    "Hot start": {"baseline": 5.03, "migration_avg": 9.71},
    "Cold start": {"baseline": 5.96, "migration_avg": 5.04},
    "Storage rebinding": {"baseline": 5.06, "migration_avg": 5.16},
    "Distributed cache": {"baseline": 20743.79, "migration_avg": 29013.77},
}


# =========================
# PARAMETRI
# =========================

PRE_TIME = 15  # secondi baseline prima
POST_TIME = 15  # secondi baseline dopo
MIGRATION_WARMUP = 10
GLOBAL_END_TIME = (
    PRE_TIME
    + MIGRATION_WARMUP
    + max(v["total_migration_time_avg"] for v in migration_duration.values())
    + POST_TIME
    + MIGRATION_WARMUP
)


# =========================
# FUNZIONI DI SUPPORTO
# =========================
def build_profile(baseline, migration_avg, total_time):
    t0 = 0
    t1 = PRE_TIME
    t2 = PRE_TIME + MIGRATION_WARMUP
    t3 = t1 + total_time
    t4 = t3 + MIGRATION_WARMUP
    t5 = t4 + POST_TIME
    t6 = GLOBAL_END_TIME

    x = [t0, t1, t2, t3, t4, t5, t6]
    y = [baseline, baseline, migration_avg, migration_avg, baseline, baseline, baseline]

    return x, y, t1, t3


def plot_profiles(data, title, ylabel, durations, outdir, log_scale=False):
    plt.figure(figsize=(11, 7))

    for name, values in data.items():
        baseline = values["baseline"]
        migration_avg = values["migration_avg"]

        total_time = durations[name]["total_migration_time_avg"]

        x, y, t_start, t_end = build_profile(
            baseline,
            migration_avg,
            total_time,
        )

        # linea
        plt.plot(x, y, marker="None", linewidth=2, label=name)

    # inizio migrazione
    plt.axvline(
        t_start, color="red", alpha=0.6, linestyle="--", label="Migration start"
    )

    plt.xlabel("Time [s]")
    plt.ylabel(ylabel)

    if log_scale:
        plt.yscale("log")

    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, 1.3),
        ncol=3,
        frameon=False
    )
    plt.tight_layout()
    fig_path = outdir / f"{title.split()[0]}.pdf"
    plt.savefig(fig_path, format="pdf")
    plt.close()


if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    parser.add_argument("--outdir", type=str, default="out", help="Output directory")
    args = parser.parse_args()

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)


    font_size = 15

    plt.rcParams.update({
        "font.size": font_size,
        "axes.titlesize": font_size,
        "axes.labelsize": font_size,
        "legend.fontsize": 18,
        "xtick.labelsize": font_size,
        "ytick.labelsize": font_size,
    })

    # =========================
    # GRAFICO CPU
    # =========================
    # Qui uso anche il picco durante la migrazione
    plot_profiles(
        data=cpu_data,
        title="CPU usage during DT migration",
        ylabel="CPU [cores]",
        durations=migration_duration,
        outdir=outdir,
        log_scale=False,
    )

    # =========================
    # GRAFICO RETE
    # =========================
    # Qui uso il profilo baseline -> migration_avg -> baseline
    # Metto scala logaritmica perché Distributed cache ha valori molto più alti delle altre
    plot_profiles(
        data=network_data,
        title="Network usage during DT migration",
        ylabel="Network [kB/s]",
        durations=migration_duration,
        outdir=outdir,
        log_scale=True,
    )

