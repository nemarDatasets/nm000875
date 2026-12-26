# NeuralReport Quality Control & Feasibility Report

Automated signal quality and feasibility summary for `Multi-level Dynamics of Brain, Hormone, Mind, and Behavior in Social Human-Robot Interaction`.

- **QC Status**: PASSED
- **Modality**: FNIRS
- **Tier**: light
- **NeuralReport Mode**: fnirs_toml_qc
- **Subjects Analyzed**: 49
- **Recordings Loaded**: 105 / 105
- **Total Recording Duration**: 48.2188 hours
- **Sampling Frequencies (Hz)**: 10.0
- **Channel Counts**: {'min': 36, 'max': 36, 'median': 36.0, 'unique': [36]}
- **Bad Channel Fraction**: 0.0000

`summary.json` covers all 105 recordings. `report.html` is the light-tier view of the first 3 subjects; it reports metadata and timelines and does not include a signal check of task responses. "PASSED" means that every recording loaded and the metadata checks found no failure. The bad-channel fraction above counts channels that are marked bad in the BIDS files or are flat or empty for a whole recording; the finer check for partly flat and saturated channels is in `code/qc/`.
