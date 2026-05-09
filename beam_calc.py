num_shapes = int(input("How many rectangular shapes are in your beam? "))

shapes = []

for i in range(num_shapes):
    print(f"\n--- Shape #{i+1} ---")
    b = float(input(f"Enter width (b) for shape {i+1} (mm): "))
    h = float(input(f"Enter height (h) for shape {i+1} (mm): "))
    y_local = float(input(f"Enter distance from bottom to the center of shape {i+1} (mm): "))
    
    area = b * h
    shapes.append({'b': b, 'h': h, 'y_local': y_local, 'area': area})

sum_Ay = 0
total_area = 0

for s in shapes:
    sum_Ay += s['area'] * s['y_local']
    total_area += s['area']

y_bar = sum_Ay / total_area

total_Ix = 0

for s in shapes:
    I_local = (s['b'] * (s['h']**3)) / 12
    d = abs(y_bar - s['y_local'])
    total_Ix += (I_local + (s['area'] * d**2))

print("\n" + "="*30)
print(f"Total Area: {total_area:.2f} mm^2")
print(f"Centroid (y_bar): {y_bar:.2f} mm from bottom")
print(f"Moment of Inertia (Ix): {total_Ix:.2f} mm^4")
print("="*30)