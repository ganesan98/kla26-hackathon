import json
import math

def overlap(lo1,hi1,lo2,hi2):
    return lo1 < hi2 - 1e-9 and lo2 < hi1 - 1e-9


def hex_touches_rect(cx,cy,a,x,y,w,h): #HEX RECTANGLE COLLISION DETECTION FUNCTION
    r = math.sqrt(3) / 2
    ap = r * a
    if not overlap(cx-a,cx+a,x,x+w): #horizontal x-axis
        return False
    if not overlap(cy-ap,cy+ap,y,y+h): #vertical y-axis
        return False
    c = r * cx + cy / 2
    if not overlap(c-ap,c+ap,r * x + y / 2,r * (x + w) + (y + h) / 2): #60deg diagonal from apothem
        return False
    c = r * cx - cy / 2
    if not overlap(c-ap,c+ap,r * x - (y+h) / 2,r * (x+w) - y /2): #-60deg diagonal from apothem
        return False
    return True #overlap scenario (all 4 axes ovelap)

def make_shots(areas,a,ox,oy): #find exact [cx,cy]
    #generated my hexagonal grid
    H = math.sqrt(3) * a
    shots = {}
    for x,y,w,h in areas: #finding candidate cols
        i_start = math.floor((x - a - ox) / (1.5 * a))
        i_end = math.ceil((x + w + a - ox) / (1.5 * a))
        for i in range(i_start,i_end + 1):
            cx = ox + 1.5 * a * i
            shift = 0
            if i % 2 == 1:
                shift = H / 2       # odd columns pushed up by half
            j_start = math.floor((y - H - oy - shift) / H) #finding candidate rows
            j_end = math.ceil((y + h + H - oy - shift) / H)
            for j in range(j_start, j_end + 1):
                cy = oy + shift + H * j
                if hex_touches_rect(cx, cy, a, x, y, w, h): #collision check + de-duplicate
                    shots[(i, j)] = [cx, cy]
    return list(shots.values())

data = json.load(open("Milestone1_input.json"))
result = []
#grid optimization
for case in data:
    a = case["side"]
    areas = case["care_areas"]
    H = math.sqrt(3) * a
    x0 = min(r[0] for r in areas)
    y0 = min(r[1] for r in areas)
    best = None
    for p in range(6):      # try 6 x 6 shifts of grid, keep one with fewest shots
        for q in range(6):
            shots = make_shots(areas, a, x0 + 3 * a * p / 6, y0 + H * q / 6)
            if best is None or len(shots) < len(best):
                best = shots
    result.append(best)
    print("case", len(result), "shots =", len(best))

json.dump(result, open("output_m1.json", "w"))
