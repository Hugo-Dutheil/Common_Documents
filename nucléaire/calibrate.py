import numpy as np
import matplotlib.pyplot as plt


params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)


def parse(file: str) -> np.array:
    data: np.array = [];
    with open(file, "r") as f:
        while True:
            line = f.readline()
            if not line:
                break
            data.append(int(line.strip()))
    return np.array(data)

def runningAverage(data: np.ndarray, Npoints=40) -> np.ndarray:
    averagedData = data.copy()
    for i in range(Npoints//2, data.size - Npoints//2):
        averagedData[i] = np.mean(data[i-Npoints//2 : i+Npoints//2])
    return averagedData

def findPeaks(data: np.array) -> np.array:
    peaks = []
    deriv = []
    for i in range(data.size-1):
        deriv.append((data[i+1]-data[i])/data.size)
    
    deriv = np.array(deriv)
    minPeakDistance = 20
    jumpDelta = np.std(deriv)/3
#     jumpDelta = 2*np.std(deriv)/5
#     jumpDelta = (max(deriv)-min(deriv))/100
    window = deriv.size//100
    i = 20
    while (i < deriv.size-window):
        if(deriv[i]-np.min(deriv[i+window//2:i+window]) > jumpDelta and deriv[i] > 0. and np.min(deriv[i+1:i+window]) < -1e-10):

            while(np.any(deriv[i:i+minPeakDistance//2] > 0.)and i < deriv.size):
                i += 1
            peaks.append(i)
            i += minPeakDistance
        i += 1
    deriv = np.array(deriv)
    print(peaks)
    return deriv, peaks

def calibrate(samples: np.ndarray, expectedPeaks: np.array = []) -> np.array:
    for i in range(samples.shape[0]):
        averagedSample = runningAverage(samples[i])
        deriv, peaks= findPeaks(averagedSample)
    return deriv, peaks
        



dataCS137 = runningAverage(parse("./Jour 1/cs137_cal1.TKA"))
dataCO57 = parse("./Jour 1/co57_cal1.TKA")
dataCO60 = runningAverage(parse("./Jour 1/co60_cal1.TKA"))
derivCS137, peaksCS137 = calibrate(np.array([dataCS137]))
derivCO60, peaksCO60 = calibrate(np.array([dataCO60]))
derivCO57, peaksCO57 = calibrate(np.array([dataCO57]))
dataCO60 = dataCO60/np.sum(dataCO60)
dataCO57 = dataCO57/np.sum(dataCO57)
dataCS137 = dataCS137/np.sum(dataCS137)

expectedPeaksCo57 = [0.8364]
expectedPeaksCo60 = [0.31, 1.48]
expectedPeaksCs137 = [0.5120, 1.174]


plt.figure()
plt.scatter(np.arange(derivCS137.size), derivCS137, s=1, color='b', label="Cs-137")
plt.scatter(np.arange(derivCO57.size), derivCO57, s=1, color='r', label="Co-57")
plt.scatter(np.arange(derivCO60.size), derivCO60, s=1, color='g', label="Co-60")
if peaksCS137:
    for peak in peaksCS137:
        plt.vlines(peak, ymin=min(derivCS137), ymax=max(derivCS137), color='b', linestyle='--')
if peaksCO60:
    for peak in peaksCO60:
        plt.vlines(peak, ymin=min(derivCO60), ymax=max(derivCO60), color='g', linestyle='--')
if peaksCO57:
    for peak in peaksCO57:
        plt.vlines(peak, ymin=min(derivCO57), ymax=max(derivCO57), color='r', linestyle='--')
plt.legend()
plt.grid(True)


_, dist = plt.subplots(constrained_layout=True)
channels_cs = np.arange(dataCS137.size)
channels_co60 = np.arange(dataCO60.size)
channels_co57 = np.arange(dataCO57.size)

bins_cs = np.arange(dataCS137.size + 1)
bins_co60 = np.arange(dataCO60.size + 1)
bins_co57 = np.arange(dataCO57.size + 1)

dist.hist(channels_cs, bins=bins_cs, weights=dataCS137,
          color='b', label="Cs-137", histtype='stepfilled', alpha=0.4)

dist.hist(channels_co60, bins=bins_co60, weights=dataCO60,
          color='g', label="Co-60", histtype='stepfilled', alpha=0.4)

dist.hist(channels_co57, bins=bins_co57, weights=dataCO57,
          color='r', label="Co-57", histtype='stepfilled', alpha=0.4)

peakAnchors = [peaksCS137[-1], peaksCO57[0]]
anchors = [662, 136]

a = (anchors[1]-anchors[0] )/(peakAnchors[1] - peakAnchors[0])
b = anchors[0] - a * peakAnchors[0]

def convertC2E(x):
    return a*x + b
def convertE2C(E):
    return (E-b)/a

secax = dist.secondary_xaxis('top', functions=(convertC2E,convertE2C))
secax.set_xlabel("Energy [keV]")
peak_energies = np.sort(np.concatenate([
    convertC2E(np.array(peaksCS137)),
    convertC2E(np.array(peaksCO60)),
    convertC2E(np.array(peaksCO57))
]))

# Get existing ticks on the energy axis
secax.set_xticks(peak_energies, minor=True)

# Style them differently
secax.tick_params(axis='x', which='major', direction='out', length=8)  # above axis
secax.tick_params(axis='x', which='minor', direction='in', length=10, colors='red')

for i,E in enumerate(peak_energies):
    dist.text(
        convertE2C(E),   # convert energy back to channel for x-position
        0.955 - 0.025*(i%2),            # slightly above the plot
        f"{E:.0f}",
        transform=dist.get_xaxis_transform(),
        ha='center',
        va='bottom',
        color='red',
        fontsize='large'
    )

if peaksCS137:
    for peak in peaksCS137:
        dist.vlines(peak, ymin=min(dataCS137), ymax=max(dataCS137), color='b', linestyle='--')
if peaksCO60:
    for peak in peaksCO60:
        dist.vlines(peak, ymin=min(dataCO60), ymax=max(dataCO60), color='g', linestyle='--')
if peaksCO57:
    for peak in peaksCO57:
        dist.vlines(peak, ymin=min(dataCO57), ymax=max(dataCO57), color='r', linestyle='--')

dist.set_xlabel(f'channels')
dist.set_ylabel(f'normalized counts')
dist.legend()
dist.grid(True)
plt.show()
