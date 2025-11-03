from pylab import *
xlim(0,20)
xticks(arange(0, 21, 5))
ylim(0,30)
yticks(arange(0, 31, 5))
n=9
x = [5, 6, 7, 8, 9, 10, 11, 12, 13,14,15]
for _ in range (10):
    n+=1
    for i in range (len(x)):
        y=[n]*len(x)
        plot(x, y,'.b')
show()