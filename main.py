radius = 4
ray_len = 8

for y in range(-ray_len, ray_len + 1):
    row = ''
    for x in range(-ray_len, ray_len + 1):
        dist = (x**2 + y**2)**0.5
        # Условие для солнца (круг)
        if dist <= radius:
            row += '*'
        # Условие для лучей (вертикальные и горизонтальные линии подальше)
        elif x == 0 and abs(y) > radius:
            row += '|'
        elif y == 0 and abs(x) > radius:
            row += '-'
        # Условие для диагональных лучей
        elif abs(x) == abs(y) and abs(x) > radius//2:
            if x * y > 0:
                row += '\\'
            else:
                row += '/'
        else:
            row += ' '
    print(row)