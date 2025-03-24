import numpy as np
import matplotlib.pyplot as plt


hits = np.array([12989., 10278., 10042., 10013]) #uncertainty sqrt(n)
time = ([567.25, 336.64, 213.72, 146.98])
currents = np.array([280., 380., 630., 920.]) #pA uncertainty 10pA
heights = np.array([920., 930., 940., 945.1]) #mm
hitspertime = hits/time

fig, findHcCIC = plt.subplots()
fig, findHcCF = plt.subplots()
findHcCIC.plot(heights, 1/currents)
findHcCF.plot(heights, 1/hitspertime)
orderCIC = np.polyfit(heights[-2:], 1/currents[-2:], deg=1)
orderCF = np.polyfit(heights[-2:], 1/hitspertime[-2:],1)
print("La hauteur critique prédite avec la CIC est", -orderCIC[1]/orderCIC[0])
print("Le tiers de la différence pour la CIC est", (-orderCIC[1]/orderCIC[0]-heights[-1] )/3. + heights[-1])
print("La hauteur critique prédite avec la CF est", -orderCF[1]/orderCF[0])
print("Le tiers de la différence pour la CF est", (-orderCF[1]/orderCF[0]-heights[-1] )/3. + heights[-1])


print("########################################")
print("############FIN DU PROGRAMME############")
print("########################################")
plt.show()

#on est censé trouver que la CF a un biais tandis que la CIC a une incertitude, c'est dû à la position dans le réacteur