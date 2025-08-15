# Traffic Sign Recognition (GTSRB) — Week 12 Project Starter

This starter gives you **Step 1** for your autonomous vehicles project: set up your environment, fetch data, and verify that everything runs.

---

## 1) Create your environment

### Option A — conda (recommended)
```bash
conda create -n tsign python=3.11 -y
conda activate tsign
pip install -r requirements.txt
```

### Option B — venv (built-in)
```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
pip install -r requirements.txt
```

> If TensorFlow fails to install on your machine, comment it out in `requirements.txt` and use PyTorch instead (both are included). You only need **one** deep learning framework.

---

## 2) Get the dataset (GTSRB)

Run the helper script (it tries the official mirrors and falls back to telling you where to click if needed):

```bash
python src/download_gtsrb.py --to ./data
```

This will create `./data/GTSRB/` with subfolders for training and testing. If auto-download fails (sometimes mirrors change), the script prints the **manual download links** and where to unzip.

---

## 3) Smoke-test the setup

Launch Jupyter and open the notebook:
```bash
jupyter notebook
```
Open `notebooks/01_data_check.ipynb` and run **all cells**. You should see:
- Dataset paths detected
- A small sample grid of images
- Basic class distribution

---

## 4) What you’ll do next (after Step 1)
- Implement preprocessing & augmentation in `src/dataset.py`
- Train a baseline CNN in `notebooks/02_baseline_cnn.ipynb`
- Track metrics and confusion matrix
- (Optional) Real-time demo with webcam/OpenCV in `src/realtime_demo.py`

Good luck! 🚗🛑
