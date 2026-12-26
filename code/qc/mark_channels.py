"""Run from the dataset root after conversion to flag suspect fNIRS channels."""
import csv
from pathlib import Path

import h5py
import numpy as np


def reasons(samples):
    # At 10 Hz each complete nonoverlapping window contains ten samples.
    windows = samples[:len(samples) // 10 * 10].reshape(-1, 10)
    flat = np.mean(np.ptp(windows, axis=1) == 0)
    repeated = np.mean(np.diff(samples) == 0)
    extreme = max(np.mean(samples == np.nanmin(samples)),
                  np.mean(samples == np.nanmax(samples)))
    if flat > 0.20:
        yield f"Constant in {flat:.2%} of one-second windows"
    if repeated > 0.50:
        yield f"Identical values in {repeated:.2%} of adjacent pairs"
    if extreme > 0.05:
        yield f"One extreme value occupies {extreme:.2%} of samples"


def update(path):
    table = path.with_name(path.name.replace("_nirs.snirf", "_channels.tsv"))
    with table.open() as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    with h5py.File(path, "r") as recording:
        data = recording["nirs/data1"]
        samples = data["dataTimeSeries"][:]
        if not np.allclose(np.diff(data["time"][:]), 0.1):
            raise ValueError("Expected a 10 Hz time axis")
    for row, values in zip(rows, samples.T, strict=True):
        notes = list(reasons(values))
        previous = row.get("status_description", "n/a")
        if previous != "n/a":
            notes = list(dict.fromkeys(previous.split(". ") + notes))
        if notes:
            row["status"] = "bad"
        row["status_description"] = ". ".join(notes) or "n/a"
    with table.open("w") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    for recording in sorted(Path(".").glob("sub-*/ses-*/nirs/*_nirs.snirf")):
        update(recording)
