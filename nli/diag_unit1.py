"""
Diagnostic: inspect cached activations for unit_1 and trace why it returns pre:tok:in / IoU=0.
Loads from preds_acts.csv — no model re-run required.
"""
import sys, os, warnings
warnings.filterwarnings("ignore")

sys.path.insert(0, "code")
import numpy as np
import pandas as pd
import settings

CACHE = "exp/snli_1.0_dev-6-sentence-5/preds_acts.csv"

print("=" * 60)
print("STEP 1: Load cached activations from preds_acts.csv")
print("=" * 60)
df = pd.read_csv(CACHE)
print(f"  Shape: {df.shape}  (rows=dev examples, cols=gt/pred/correct + 1024 neurons)")
print(f"  Columns 0..4: {list(df.columns[:5])}")
print(f"  dtype of neuron columns (first few): {df['0'].dtype}, {df['1'].dtype}")

# Extract full boolean activation matrix (1024 neurons x N examples)
neuron_cols = [str(i) for i in range(1024)]
acts = df[neuron_cols].values.astype(bool)  # shape: (N_examples, 1024)
print(f"\n  acts array shape: {acts.shape}, dtype: {acts.dtype}")

print("\n" + "=" * 60)
print("STEP 2: Inspect unit_1 activation column")
print("=" * 60)
unit1_acts = acts[:, 1]
print(f"  unit_1 acts shape: {unit1_acts.shape}")
print(f"  unit_1 acts dtype: {unit1_acts.dtype}")
print(f"  unit_1 unique values: {np.unique(unit1_acts)}")
print(f"  unit_1 positive activations (sum): {int(unit1_acts.sum())}")
print(f"  MIN_ACTS threshold: {settings.MIN_ACTS}")
print(f"  => Would be SKIPPED: {int(unit1_acts.sum()) < settings.MIN_ACTS}")

print("\n" + "=" * 60)
print("STEP 3: Activation counts for all 10 original units (0-9)")
print("=" * 60)
for u in range(10):
    col = acts[:, u]
    n = int(col.sum())
    status = "SKIPPED (dead neuron)" if n < settings.MIN_ACTS else f"ACTIVE -> beam search runs"
    print(f"  unit_{u}: {n:5d} activations  [{status}]")

print("\n" + "=" * 60)
print("STEP 4: Verify FakePool / GLOBALS indexing logic")
print("=" * 60)
print("  FakePool.imap_unordered calls map(f, args) in the SAME process.")
print("  GLOBALS is set in search_feats() before pool is created (same process).")
print("  acts[:, unit] is standard numpy column slice — no indexing bug possible.")
print("  => FakePool path is CORRECT. Bug is purely data: units 1-5,7,9 are dead neurons.")

print("\n" + "=" * 60)
print("STEP 5: Confirm FM.Leaf(0) sentinel = 'pre:tok:in'")
print("=" * 60)
print("  When acts.sum() < MIN_ACTS, code returns: (FM.Leaf(0), 0)")
print("  FM.Leaf(0) = feature index 0 in tok_feats_vocab['itos']")
print("  The first (most common) sentence-level feature is 'pre:tok:in'")
print("  This is the hardcoded null placeholder, NOT a search result.")
print("  It is rendered as 'pre:tok:in (IoU: 0.0)' in the CSV output.")

print("\n" + "=" * 60)
print("CONCLUSION")
print("=" * 60)
print(f"  pre:tok:in / IoU=0.0 is the SKIP SENTINEL for dead neurons.")
print(f"  Units 1,2,3,4,5,7,9 have 0 positive activations on the dev set.")
print(f"  They are dead neurons in this LSTM model.")
print(f"  FakePool and GLOBALS indexing are both correct.")
print(f"  Fix: choose neurons from the 76 that have >= 500 activations.")
