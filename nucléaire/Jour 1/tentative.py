import numpy as np
from scipy.signal import find_peaks
from scipy.fft import fft, fftfreq


counts = []
with open("./long_measurement.tka", "r") as f:
    while(True):
        line = f.readline()
        if not line:
            break
        counts.append(int(line))

counts = np.array(counts) 
dt = 5.6e-6/248
delays = np.arange(counts.size)*dt
coincidence_window = 8.48e-7

def estimate_frequencies(counts, delays, coincidence_window,
                         smooth=True, debug=True):
    """
    Estimate two pulse frequencies from coincidence vs delay data.

    Parameters
    ----------
    counts : array-like
        Coincidence counts C(tau)
    delays : array-like
        Delay values tau (must be evenly spaced)
    coincidence_window : float
        Coincidence time window (same units as delays)
    smooth : bool
        Apply light smoothing
    debug : bool
        Print intermediate info

    Returns
    -------
    dict with:
        f1, f2 : estimated frequencies
        T1, T2 : estimated periods
        beat_frequency
    """

    counts = np.asarray(counts)
    delays = np.asarray(delays)

    # --- Step 1: Ensure uniform spacing ---
    d_tau = np.mean(np.diff(delays))

    # --- Step 2: Detrend / normalize ---
    counts_proc = counts - np.mean(counts)

    # Optional smoothing (window ~ coincidence window)
    if smooth:
        window_pts = max(3, int(coincidence_window / d_tau))
        kernel = np.ones(window_pts) / window_pts
        counts_proc = np.convolve(counts_proc, kernel, mode='same')

    # --- Step 3: FFT ---
    N = len(counts_proc)
    fft_vals = np.abs(fft(counts_proc))
    freqs = fftfreq(N, d_tau)

    # Keep only positive frequencies
    mask = freqs > 0
    freqs = freqs[mask]
    fft_vals = fft_vals[mask]

    # --- Step 4: Find dominant frequency peaks ---
    peak_idx, _ = find_peaks(fft_vals, height=np.max(fft_vals)*0.1)

    if len(peak_idx) < 2:
        raise RuntimeError("Not enough spectral peaks found.")

    dominant_freqs = freqs[peak_idx]
    dominant_powers = fft_vals[peak_idx]

    # Sort by power
    order = np.argsort(dominant_powers)[::-1]
    dominant_freqs = dominant_freqs[order]

    # Take top 2 as candidates
    f1, f2 = dominant_freqs[:2]

    # Sort so f1 < f2
    f1, f2 = sorted([f1, f2])

    # --- Step 5: Peak spacing sanity check ---
    peaks, _ = find_peaks(counts_proc, height=np.max(counts_proc)*0.3)

    if len(peaks) > 2:
        peak_delays = delays[peaks]
        spacings = np.diff(peak_delays)

        # Histogram of spacings
        hist, bin_edges = np.histogram(spacings, bins=20)
        dominant_spacing = bin_edges[np.argmax(hist)]

        if debug:
            print("Dominant peak spacing (time domain):", dominant_spacing)

    # --- Step 6: Compute periods ---
    T1 = 1 / f1
    T2 = 1 / f2

    beat_frequency = abs(f2 - f1)

    if debug:
        print(f"f1 ≈ {f1:.5f}, f2 ≈ {f2:.5f}")
        print(f"T1 ≈ {T1:.9f}, T2 ≈ {T2:.9f}")
        print(f"Beat frequency ≈ {beat_frequency:.5f}")

    return {
        "f1": f1,
        "f2": f2,
        "T1": T1,
        "T2": T2,
        "beat_frequency": beat_frequency
    }
print(np.sum(counts))
beta = 50
gamma = 3_160_000

betaTot = beta/10 
gammaTot = gamma/10

mbg = betaTot*gammaTot
mm = np.sum(counts)/(3600*70)
print("mbg = ", mbg)
print(mm, mm-coincidence_window*mbg)
activity = mbg/(mm - coincidence_window*mbg)

print(betaTot, gammaTot)
print(activity)
print("Life = ", np.log(1e9/activity)*42.4/np.log(2))

# _ = estimate_frequencies(counts, delays, coincidence_window)
