from pylab import *
xlim(0,20)
xticks(arange(0, 21, 5))
ylim(2.0,4.0)
yticks(arange(2.0, 4.5, 0.5))
x = [5, 6, 7, 8, 9, 10, 11, 12, 13,14,15]
y=[3]*len(x)
plot(x, y,'.b')
show()
