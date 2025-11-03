from pylab import *
xlim(-6,6)
xticks(arange(-6, 7, 2))
ylim(-6,6)
yticks(arange(-6, 7, 2))
indice=-3
x=[]
y=[]
while len(x)!=100:
    x.append(indice)
    indice+=0.01
indice=0
for i in range (len(x)):
    y.append(indice)
    indice+=0.01
plot(x, y,'.r')
indice=-5
x=[]
y=[]
while len(x)!=500:
    x.append(indice)
    indice+=0.01
for i in range (len(x)):
    y.append(indice)
    indice+=0.01
plot(x, y,'.b')
show()