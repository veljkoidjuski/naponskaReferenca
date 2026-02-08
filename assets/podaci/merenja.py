import numpy as np
import scipy as sp
from matplotlib import pyplot as plt

fs = 1 / 2e-8
nyq = fs / 2
b, a = sp.signal.butter(
    N=4,
    Wn= 2000000 / nyq,
    btype='low'
)


c, napajanje = np.load("1m.npy", allow_pickle = True).item()["CHAN1"]
_, izlaz = np.load("1m.npy", allow_pickle = True).item()["CHAN2"]

print(c)

#while True:
#	pass

napajanje = napajanje[::10]
izlaz = izlaz[::10]

lsb = np.mean(np.diff(np.unique(napajanje)))
napajanje += np.random.uniform(-0.5*lsb, 0.5*lsb, napajanje.shape)

lsb = np.mean(np.diff(np.unique(izlaz)))
izlaz += np.random.uniform(-0.5*lsb, 0.5*lsb, izlaz.shape)

x = np.linspace(0, 0.00012, 6000)


napajanje = sp.signal.filtfilt(b, a, napajanje)
izlaz = sp.signal.filtfilt(b, a, izlaz)

#napajanje = sp.signal.savgol_filter(napajanje, 1000, 2)
#izlaz = sp.signal.savgol_filter(izlaz, 1000, 2)
plt.plot(x, napajanje)
plt.plot(x, izlaz)
plt.show()

num = 0

for i in range (1, 6000):
	num += ((napajanje[i]-napajanje[i-1])/(5999*(izlaz[i]-izlaz[i-1])))
	
print(num)