# Paper/report match of this deposit

- Repository record: Topoglu, Yigit (first author) (2026). Multi-level Dynamics of Brain, Hormone, Mind, and Behavior in Social Human-Robot Interaction. https://doi.org/10.5281/zenodo.20942415
- Association: no-paper (data statement: Zenodo record 10.5281/zenodo.20942415 (raw fNIRS, oxytocin, behaviour, questionnaires of the multimodal HRI study); the Science Robotics paper ( [...]; N: 50 participants with raw fNIRS (one with technical issues); 24 in a validation study / deposit 49 sub-* folders, 105 sessions; task: face-to-face decision-making with a humanoid robot (Island Survival, Save the Art) / deposit TaskName hri; device: raw light intensity at 730/850 nm + ambient per optode (fNIR Devices / COBI) / deposit fNIR Devices 2000S Imager; 18 optodes; 730/850; 10 Hz; authors: Topoglu Y., ..., Ayaz H. / deposit same nine authors).
- Match made by the facts lane against commit 7171e4b6f2e701f13f59127fa7a7446ed23200d5; written into the deposit by the paperenrich writer lane (subagent 9150a19c).
- Licence of the copy used: CC-BY.
- Quotes are verbatim from the paper/report; quotes that the privacy screen flags are withheld (source/page kept).
- Verdicts: agree = same value; fill = stated by the paper/report, missing in the deposit; disagree = different value (the data are kept; see README Known issues).

| fact | deposit value | paper value | verdict | quote | source/page |
| --- | --- | --- | --- | --- | --- |
| device.wavelengths_nm | 730, 850 | 730, 850 | agree | "in the order of 730nm light, Ambient light, and 850nm light" | doi:10.5281/zenodo.20942415, record > description (Abstract), paragraph 9 |
| placement.n_channels | 18 | 16 | disagree (note: 16 'optodes' (fNIR Devices channel naming) in the averaged spreadsheets; the raw files hold 18) | "Optode1-16: Average HbO concentration changes for the specified task block for each optode." | doi:10.5281/zenodo.20942415, record > description (Abstract), paragraph 30 |
| placement.regions | not stated | left dorsolateral PFC, left medial PFC, right medial PFC, right dorsolateral PFC | fill | "LDLPFC: Left dorsolateral PFC activity, calculated by the average of Optodes 1-4.LMPFC: Left medial PFC activity" | doi:10.5281/zenodo.20942415, record > description (Abstract), paragraph 19 |
| participants.n | 49 | 50 | disagree (note: main study; the release notes technical issues for one participant (deposit 49)) | "All raw light intensity data for 50 participants" | doi:10.5281/zenodo.20942415, record > description (Abstract), paragraph 7 |
