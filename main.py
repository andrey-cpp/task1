import math

H = 1000    # высота оси A2/A3 над полом
L3 = 920    # длина звена от A3 до рабочей точки

def solve_for_point(x, y, h=350, H=H, L3=L3):
    R = math.hypot(x, y)
    a1 = math.degrees(math.atan2(y, x))
    drop = H - h
    if abs(drop) > L3:
        raise ValueError("Точка по высоте недостижима")
    a3 = math.degrees(math.asin(drop / L3))
    a2 = R - L3 * math.cos(math.radians(a3))
    return {"R_mm": R, "A1_deg": a1, "A3_deg": a3, "A2_mm": a2, "height_mm": h}

A = solve_for_point(350, 1450, h=350)
B = solve_for_point(-1300, 300, h=350)

for name, res in [("A(350,1450)", A), ("B(-1300,300)", B)]:
    print(name, {k: round(v, 2) for k, v in res.items()})
