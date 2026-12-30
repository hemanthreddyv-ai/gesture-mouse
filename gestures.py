import math

def distance(a,b):
    return math.hypot(a[0]-b[0], a[1]-b[1])

def classify(p):
    scale=max(distance(p[0],p[9]),0.001)
    pinch=lambda i: distance(p[4],p[i])/scale
    extended=lambda i,j: distance(p[i],p[0]) > distance(p[j],p[0])*1.15
    if pinch(8)<0.32: return 'left'
    if pinch(12)<0.32: return 'right'
    if extended(8,6) and extended(12,10) and not extended(16,14) and not extended(20,18): return 'swipe' if distance(p[8],p[12])/scale < 0.30 else 'scroll'
    if extended(8,6) and not extended(12,10) and not extended(16,14) and not extended(20,18): return 'move'
    return 'idle'

def target(p,w,h):
    clamp=lambda x: max(0,min(1,x))
    return (10+clamp((p[8][0]-.15)/.7)*(w-20),10+clamp((p[8][1]-.15)/.7)*(h-20))


def swipe_direction(start, end, minimum=.13):
    dx,dy=end[0]-start[0],end[1]-start[1]
    if abs(dx)>=minimum and abs(dx)>1.5*abs(dy): return 'right' if dx>0 else 'left'
    if abs(dy)>=minimum and abs(dy)>1.5*abs(dx): return 'down' if dy>0 else 'up'
    return None
