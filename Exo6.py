from pylab import *
xlim(0,50)
xticks(arange(0, 51, 10))
ylim(0,50)
yticks(arange(0, 51, 10))
indice=10
x=[]
y=[]
while indice!=40:
    x.append(indice)
    indice+=1
for i in range (len(x)):
    y.append(10+i)
plot(x, y,'.b')
show()