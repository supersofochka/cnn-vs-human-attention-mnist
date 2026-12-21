# Where do CNNs and humans find the information to recognize a digit?

> **Status:** work in progress. The analyses and results in this repository are preliminary.

This repository compares **where a convolutional neural network (CNN) relies on the image** to recognize a handwritten digit with **where humans find useful information** when they reveal the same digit patch by patch.

- **Humans:** behavioral data from Baruah et al. (2023). Participants uncover a hidden MNIST digit one 5 × 5 patch at a time (12 clicks) and report, after each click, which digit(s) it might be. From these data we compute *information-gain maps*: which clicks improved the participants' answer more than an average click of the same rank.
- **CNN:** 10 small CNNs trained on MNIST with different random seeds. For each of the 150 stimuli of the experiment we compute
  - **occlusion maps** (Zeiler & Fergus, 2014): a black 5 × 5 window is moved over the image, and the drop of the true-class probability shows the regions the model relies on;
  - **anti-occlusion maps**: the inverse, a white 5 × 5 window, which shows where *adding* ink would change the model's answer.

The two kinds of maps are compared with several similarity measures (Pearson, Jensen-Shannon, chi-square), permutation tests, partial correlations that control for simple geometric factors (ink, centre bias, proximity to the stroke), and a split-half noise ceiling of the human data.

The occlusion images are generated with my library [occlusion-patches](https://github.com/supersofochka/occlusion-patches).

## Notebooks

Run them in order; each one saves its results for the next.

| Notebook | Content |
|---|---|
| [`01_train_cnns.ipynb`](../../Downloads/cnn-vs-human-attention-mnist/notebooks/01_train_cnns.ipynb) | Training of 10 CNNs on MNIST that differ only by their random seed |
| [`02_baruah_data.ipynb`](../../Downloads/cnn-vs-human-attention-mnist/notebooks/02_baruah_data.ipynb) | The human data: description, stimuli, check of the coordinate convention |
| [`03_occlusion_and_gain_maps.ipynb`](../../Downloads/cnn-vs-human-attention-mnist/notebooks/03_occlusion_and_gain_maps.ipynb) | Occlusion maps, human information-gain maps, and their comparison |
| [`04_anti_occlusion.ipynb`](../../Downloads/cnn-vs-human-attention-mnist/notebooks/04_anti_occlusion.ipynb) | Anti-occlusion maps, comparison with the human maps (per digit and per image), controls and noise ceiling |

## Running the code

**Google Colab (recommended).** Open a notebook in Colab, select a GPU runtime and run all cells. Results are saved to `MyDrive/AttentionMNIST_project/` on your Google Drive (the path is set in the first cell of each notebook).

**Locally.**

```bash
git clone https://github.com/supersofochka/cnn-vs-human-attention-mnist.git
cd cnn-vs-human-attention-mnist
pip install -r requirements.txt
cd notebooks
jupyter lab
```

Results are then saved to a `workdir/` folder at the root of the repository (not tracked by git).

**Data.** Nothing needs to be downloaded by hand: notebook 01 downloads MNIST with `torchvision`, and notebook 02 clones the public repository of Baruah et al. ([github.com/Murchana/AttentionMNIST](https://github.com/Murchana/AttentionMNIST)). The data are not redistributed here.

## Main methodological choices

- **Stimuli.** Baruah et al. cropped the empty borders of the MNIST images (28 × 28 → 25 × 27). The black borders are added back (1 row on top, 0 columns on the left) instead of resizing the digits or retraining the CNNs.
- **Coordinates.** In the human data, `x` is the row and `y` the column (0-indexed). This convention was chosen because it makes the click maps follow the ink of the digits (notebook 02).
- **Occlusion.** 5 × 5 window (the size of the patch revealed by a click), stride 1, window centres inside the stimulus only, fill applied to the raw pixels before normalization, mean over the 10 CNNs.
- **Normalization.** Before averaging maps over stimuli, negative values are set to 0 and each map is scaled to sum to 1, so that every stimulus has the same weight.

## References

- Baruah, M., Banerjee, B., Nagar, A. K., & Marois, R. (2023). AttentionMNIST: a mouse-click attention tracking dataset for handwritten numeral and alphabet recognition. *Scientific Reports*, 13. https://doi.org/10.1038/s41598-023-29880-7
- Zeiler, M. D., & Fergus, R. (2014). Visualizing and understanding convolutional networks. *ECCV 2014*.
- Stefani, M., et al. (2026). Bridging human and model attention: explainability analysis of CNN, Mamba, and ViT architectures with gaze-based validation. *arXiv:2610.12703*.

## Acknowledgements

Developed during a research internship at the Laboratoire Vision Action Cognition (Université Paris Cité), under the supervision of Alain Guillaume.

## License

The code is released under the MIT License (see [LICENSE](../../Downloads/cnn-vs-human-attention-mnist/LICENSE)). The data of Baruah et al. are subject to their own terms.
