import math, os, random, struct, zlib

W = H = 1024
px = bytearray(W * H * 3)

def blend(x, y, c, a=255):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        if a >= 255:
            px[i:i+3] = bytes(c)
        else:
            for k in range(3):
                px[i+k] = (c[k] * a + px[i+k] * (255-a)) // 255

def rect(x0, y0, x1, y1, c, a=255):
    for y in range(max(0,int(y0)), min(H,int(y1))):
        for x in range(max(0,int(x0)), min(W,int(x1))):
            blend(x, y, c, a)

def ellipse(cx, cy, rx, ry, c, a=255, rot=0):
    ca, sa = math.cos(rot), math.sin(rot)
    R = int(max(rx, ry)) + 2
    for y in range(int(cy-R), int(cy+R+1)):
        for x in range(int(cx-R), int(cx+R+1)):
            dx, dy = x-cx, y-cy
            u = (dx*ca + dy*sa) / rx
            v = (-dx*sa + dy*ca) / ry
            d = u*u + v*v
            if d <= 1:
                blend(x, y, c, a if d < .94 else int(a*.55))

def circle(cx, cy, r, c, a=255):
    ellipse(cx, cy, r, r, c, a)

def polygon(points, c, a=255):
    ys = [p[1] for p in points]
    for y in range(max(0,int(min(ys))), min(H,int(max(ys))+1)):
        nodes = []
        for i in range(len(points)):
            x1,y1 = points[i]; x2,y2 = points[(i+1)%len(points)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(x1 + (y-y1)*(x2-x1)/(y2-y1))
        nodes.sort()
        for i in range(0, len(nodes)-1, 2):
            rect(nodes[i], y, nodes[i+1]+1, y+1, c, a)

def line(x1, y1, x2, y2, width, c, a=255):
    steps = max(2, int(math.hypot(x2-x1, y2-y1)*2))
    for i in range(steps+1):
        t = i/steps
        circle(x1+(x2-x1)*t, y1+(y2-y1)*t, width/2, c, a)

def arc(cx, cy, rx, ry, start, end, width, c, a=255):
    steps = 90
    prev = None
    for i in range(steps+1):
        t = start + (end-start)*i/steps
        p = (cx+rx*math.cos(t), cy+ry*math.sin(t))
        if prev: line(prev[0], prev[1], p[0], p[1], width, c, a)
        prev = p

def star(cx, cy, r, c, a=255):
    pts=[]
    for i in range(10):
        ang=-math.pi/2+i*math.pi/5
        rr=r if i%2==0 else r*.45
        pts.append((cx+rr*math.cos(ang),cy+rr*math.sin(ang)))
    polygon(pts,c,a)

INK=(48,35,58); CREAM=(255,241,214); ORANGE=(244,132,43); DARKOR=(196,82,28)
LIGHTOR=(255,178,92); TEAL=(35,111,117); RED=(218,65,72); GOLD=(250,190,62)
PINK=(244,140,160); BLUE=(70,130,190); PURPLE=(112,82,160)

# room: dawn wall, wallpaper, floor
for y in range(H):
    t=y/H
    c=(int(154+70*t),int(205+25*t),int(199-35*t)) if y<720 else (int(139-25*t),int(92-15*t),int(62-10*t))
    rect(0,y,W,y+1,c)
for yy in range(45,700,86):
    for xx in range(35+(yy//86%2)*43,1024,86):
        star(xx,yy,10,(255,255,255),70)
        circle(xx+34,yy+34,5,(255,255,255),55)
for x in range(-200,1200,128):
    line(x,1024,x+190,720,5,(105,66,45),120)
rect(0,712,W,730,(92,58,48))

# window with sunrise, curtains
rect(58,58,382,438,(92,62,78)); rect(78,78,362,418,(255,205,128))
circle(220,330,105,(255,145,76)); circle(220,330,78,(255,190,92))
for i in range(12):
    a=i*math.pi/6
    line(220+118*math.cos(a),330+118*math.sin(a),220+148*math.cos(a),330+148*math.sin(a),9,(255,166,82),150)
polygon([(78,418),(180,300),(270,418)],(112,154,130))
polygon([(210,418),(315,275),(362,418)],(82,130,116))
line(220,78,220,418,12,(92,62,78)); line(78,248,362,248,12,(92,62,78))
for side in (0,1):
    x=58 if side==0 else 330
    polygon([(x,48),(x+72,48),(x+48,455),(x+8,455)],RED)
    for i in range(5): line(x+12+i*13,60,x+8+i*10,440,5,(165,38,55),130)
rect(42,38,398,62,(120,70,72))

# picture, shelf, hanging stars (no words anywhere)
rect(690,72,945,255,(92,62,78)); rect(710,92,925,235,(210,235,225))
circle(865,145,34,GOLD); polygon([(710,235),(790,150),(855,235)],TEAL); polygon([(800,235),(885,165),(925,235)],(55,145,135))
for x,y,r in [(455,105,22),(535,70,15),(610,125,18),(650,62,12)]:
    line(x,0,x,y-r,3,INK,120); star(x,y,r,GOLD)
rect(430,292,660,310,(120,74,58))
for i,c in enumerate([RED,BLUE,GOLD,PURPLE,TEAL,PINK]):
    rect(448+i*31,238-(i%3)*12,474+i*31,292,c)
ellipse(625,262,27,32,BLUE); star(625,262,13,CREAM)

# rug
ellipse(512,905,470,112,(150,62,92)); ellipse(512,905,405,88,(218,105,112)); ellipse(512,905,330,64,(244,174,126))
for x in range(180,870,72): star(x,905,13,(255,240,205),150)

# bed
rect(250,430,985,735,(112,66,76))
for x in range(285,970,92): rect(x,455,x+24,710,(88,50,66))
ellipse(610,650,410,150,(255,238,218))
ellipse(610,690,425,145,(76,137,166))
for i in range(9):
    arc(250+i*92,650,62,105,0.15,2.9,18,(112,184,198),170)
ellipse(390,555,180,82,CREAM); ellipse(390,545,160,68,(255,250,235))
ellipse(835,565,150,70,(255,225,190))

# giant sleeping orange cat, sprawled diagonally
ellipse(625,640,355,185,ORANGE,255,-.12)
ellipse(610,690,285,125,(255,196,128),255,-.08)
ellipse(455,610,150,120,ORANGE,255,.35)
# stripes on body
for i,x in enumerate(range(430,850,62)):
    arc(x,545+((i*37)%55),34,95,.25,2.65,17,DARKOR,190)
# hind leg and foot
ellipse(845,735,150,72,ORANGE,255,-.25)
ellipse(945,765,72,48,LIGHTOR,255,-.2)
for dx in (-32,0,32): arc(945+dx,748,13,22,3.4,6.0,6,DARKOR)
# tail curling off bed, tip still asleep
arc(905,610,105,150,-1.2,2.2,48,ORANGE)
arc(905,610,105,150,-.4,.7,50,DARKOR)
arc(905,610,105,150,1.25,1.75,50,DARKOR)
circle(822,735,34,LIGHTOR)
# head on pillow, blissful
polygon([(690,430),(725,320),(790,405)],ORANGE); polygon([(705,415),(728,355),(765,405)],PINK)
polygon([(855,405),(935,330),(940,455)],ORANGE); polygon([(875,405),(922,365),(925,435)],PINK)
circle(805,505,158,ORANGE)
ellipse(805,565,112,82,(255,205,150))
for x in (735,805,875): arc(x,382,24,58,.25,2.9,15,DARKOR,200)
arc(735,505,43,25,.15,2.95,11,INK)       # closed eye
arc(875,505,43,25,.15,2.95,11,INK)       # closed eye
polygon([(790,548),(822,548),(806,570)],(205,72,92))
arc(778,570,28,22,.1,2.7,7,INK); arc(835,570,28,22,.45,3.05,7,INK)
circle(705,565,34,PINK,110); circle(910,565,34,PINK,110)
for s in (-1,1):
    for i,dy in enumerate((-18,0,18)):
        line(805+s*72,552+dy,805+s*205,532+dy*2,5,(255,250,240),220)
# sleep bubbles from nose
for x,y,r in [(850,455,16),(895,405,24),(955,340,34),(985,255,25)]:
    circle(x,y,r,(225,246,255),105); arc(x,y,r,r,3.6,5.7,5,(255,255,255),210)

# front paw draped over the clock, pressing snooze
ellipse(455,690,190,68,ORANGE,255,.28)
ellipse(300,742,105,58,LIGHTOR,255,.15)
for dx in (-48,-16,16,48): arc(300+dx,720,15,25,3.3,6.1,7,DARKOR)

# exhausted alarm clock in foreground
line(190,820,145,925,24,INK); line(330,820,380,925,24,INK)
ellipse(132,935,48,20,INK); ellipse(392,935,48,20,INK)
# bells: one dented, one used as a cushion by the paw
ellipse(150,505,92,58,GOLD,255,-.65); ellipse(150,505,92,58,(0,0,0),0)
arc(150,505,92,58,3.4,6.1,13,(190,125,30))
ellipse(382,500,92,58,GOLD,255,.65); arc(382,500,92,58,3.2,6.0,13,(190,125,30))
circle(112,455,24,RED); circle(420,450,24,RED)
line(205,555,150,505,20,INK); line(330,555,382,500,20,INK)
circle(266,690,178,RED); circle(266,690,151,CREAM); circle(266,690,151,(255,255,255),0)
arc(266,690,151,151,0,6.283,10,(190,45,58))
for i in range(12):
    a=i*math.pi/6; r1=118 if i%3==0 else 128
    line(266+r1*math.cos(a),690+r1*math.sin(a),266+140*math.cos(a),690+140*math.sin(a),10 if i%3==0 else 6,INK)
# drooping hands, nearly giving up
line(266,690,266,585,15,INK); line(266,690,355,742,12,INK); circle(266,690,18,RED)
# clock face: exhausted squeezed eyes and wavy mouth over the dial
arc(205,665,34,20,3.25,6.05,10,INK); arc(330,665,34,20,3.25,6.05,10,INK)
line(172,632,238,650,9,INK); line(298,650,364,632,9,INK)
for i in range(5): arc(225+i*22,765,13,12,3.14,6.28,7,INK)
circle(165,720,25,PINK,100); circle(372,720,25,PINK,100)
# sweat drops and shake marks
for x,y in [(80,610),(58,690),(455,610),(478,700)]:
    polygon([(x,y-34),(x-17,y+12),(x+17,y+12)],BLUE); circle(x,y+12,17,BLUE)
for x,y,a in [(70,500,-.7),(48,570,-.25),(470,500,.7),(492,575,.25)]:
    line(x,y,x+42*math.cos(a),y+42*math.sin(a),9,GOLD)
# skinny arms: cymbal in one hand, feather in the other
line(105,735,35,650,17,INK); ellipse(38,625,52,20,GOLD,255,-.5); circle(38,625,13,(190,125,30))
line(430,730,520,640,17,INK)
ellipse(552,598,28,72,(245,248,255),255,.65); line(520,650,585,545,6,BLUE)
for i in range(6): line(535+i*8,630-i*14,565+i*7,612-i*15,4,(170,205,235))

# the cat's paw lands on the clock's bell and holds it down, still asleep
ellipse(430,585,150,52,ORANGE,255,.45)
ellipse(368,528,82,48,LIGHTOR,255,.35)
for dx in (-42,-14,14,42): arc(368+dx,505,13,22,3.3,6.1,7,DARKOR)
# earplugs: the cat came prepared
circle(688,470,24,PINK); circle(688,470,12,(205,90,130))
circle(928,470,24,PINK); circle(928,470,12,(205,90,130))

# evidence of every failed attempt scattered around
# drum with broken sticks
ellipse(735,880,105,38,RED); rect(630,880,840,965,RED); ellipse(735,965,105,34,(165,38,55))
ellipse(735,880,88,29,CREAM); star(735,880,20,GOLD)
line(640,835,725,875,11,(150,96,55)); line(835,820,760,872,11,(150,96,55)); circle(632,832,15,CREAM)
# tipped bucket and puddle (cat stayed dry)
polygon([(70,855),(175,855),(150,955),(95,955)],BLUE); ellipse(122,855,54,17,(150,205,240))
ellipse(235,962,125,28,(105,185,230),180); ellipse(205,955,55,15,(210,245,255),190)
# empty coffee cup, trumpet bent double
polygon([(885,855),(965,855),(950,925),(900,925)],PURPLE); arc(972,890,28,30,-1.4,1.4,10,PURPLE)
ellipse(925,855,42,12,(92,55,42))
line(520,930,650,880,24,GOLD); polygon([(650,880),(725,830),(725,930)],GOLD); ellipse(725,880,18,52,(255,220,130))
arc(520,930,42,42,2.6,5.6,15,(190,125,30))
# feathers, confetti, yarn, slippers
rng=random.Random(42)
for _ in range(46):
    x,y=rng.randrange(35,990),rng.randrange(760,990)
    ellipse(x,y,rng.randrange(9,22),rng.randrange(4,8),rng.choice([(255,255,255),(255,220,235),(205,235,255)]),190,rng.random()*3)
for _ in range(90):
    x,y=rng.randrange(20,1005),rng.randrange(90,980)
    rect(x,y,x+rng.randrange(5,15),y+4,rng.choice([RED,GOLD,BLUE,PINK,TEAL]),170)
circle(95,985,38,PINK)
for r in (28,19,10): arc(95,985,r,r,0,6.28,5,(205,90,130))
line(130,975,300,1000,6,(205,90,130))
ellipse(455,975,58,24,TEAL); ellipse(575,985,58,24,TEAL)
star(455,970,13,CREAM); star(575,980,13,CREAM)

# deterministic paper grain: dense print texture, keeps the joke clean
for _ in range(90000):
    x=rng.randrange(W); y=rng.randrange(H); i=(y*W+x)*3; d=rng.randrange(-13,14)
    for k in range(3): px[i+k]=max(0,min(255,px[i+k]+d))

def chunk(kind, data):
    return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)
raw=b''.join(b'\x00'+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
png=(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))
     +chunk(b'IDAT',zlib.compress(raw,6))+chunk(b'IEND',b''))
os.makedirs('/output',exist_ok=True)
with open('/output/entry.png','wb') as f: f.write(png)
print(len(png))
