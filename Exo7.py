from pylab import *
xlim(0,25)
xticks(arange(0, 26, 5))
ylim(0,50)
yticks(arange(0, 46, 5))
indice=0
x=[]
y=[]
while indice!=20:
    x.append(indice)
    indice+=1
indice=0
for i in range (len(x)):
    y.append(indice)
    indice+=2
plot(x, y,'.r')
indice=0
y=[]
for i in range (len(x)):
    y.append(indice)
    indice+=1
plot(x, y,'.b')
y=[]
indice=0
for i in range (len(x)):
    y.append(indice)
    indice+=0.25
plot(x, y,'.r')
show()