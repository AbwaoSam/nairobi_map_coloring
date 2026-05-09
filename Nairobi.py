# NAIROBI SUB-COUNTIES MAP COLORING - Task 2(b)

import matplotlib.pyplot as plt
from constraint import Problem
from matplotlib.patches import Circle, FancyBboxPatch
from matplotlib.patches import Patch as MPLPatch

print("=" * 60)
print("TASK 2(b): NAIROBI SUB-COUNTIES MAP COLORING")
print("=" * 60)

# ============ NAIROBI SUB-COUNTIES DATA ============
nairobi_data = {
    'Westlands': {'lat': -1.2646, 'lon': 36.8008, 
                  'neighbors': ['Dagoretti North', 'Starehe', 'Mathare']},
    'Dagoretti North': {'lat': -1.2911, 'lon': 36.7750, 
                        'neighbors': ['Westlands', 'Dagoretti South', 'Kibra']},
    'Dagoretti South': {'lat': -1.3114, 'lon': 36.7339, 
                        'neighbors': ['Dagoretti North', 'Langata', 'Kibra']},
    'Langata': {'lat': -1.3826, 'lon': 36.7160, 
                'neighbors': ['Dagoretti South', 'Kibra', 'Embakasi South']},
    'Kibra': {'lat': -1.3196, 'lon': 36.7930, 
              'neighbors': ['Dagoretti North', 'Dagoretti South', 'Langata', 'Roysambu']},
    'Roysambu': {'lat': -1.2206, 'lon': 36.8661, 
                 'neighbors': ['Kibra', 'Kasarani', 'Embakasi North', 'Embakasi Central']},
    'Kasarani': {'lat': -1.2183, 'lon': 36.8992, 
                 'neighbors': ['Roysambu', 'Ruaraka', 'Embakasi North']},
    'Ruaraka': {'lat': -1.2362, 'lon': 36.8753, 
                'neighbors': ['Kasarani', 'Embakasi East', 'Embakasi North']},
    'Embakasi West': {'lat': -1.3155, 'lon': 36.8486, 
                      'neighbors': ['Embakasi East', 'Embakasi South', 'Kamukunji']},
    'Embakasi East': {'lat': -1.2937, 'lon': 36.9097, 
                      'neighbors': ['Ruaraka', 'Embakasi West', 'Embakasi North', 'Embakasi Central']},
    'Embakasi South': {'lat': -1.3462, 'lon': 36.8522, 
                       'neighbors': ['Langata', 'Embakasi West', 'Embakasi Central', 'Makadara']},
    'Embakasi North': {'lat': -1.2580, 'lon': 36.9001, 
                       'neighbors': ['Roysambu', 'Kasarani', 'Ruaraka', 'Embakasi East', 'Embakasi Central']},
    'Embakasi Central': {'lat': -1.2896, 'lon': 36.8778, 
                         'neighbors': ['Roysambu', 'Embakasi East', 'Embakasi North', 'Embakasi South', 'Kamukunji']},
    'Kamukunji': {'lat': -1.2856, 'lon': 36.8300, 
                  'neighbors': ['Embakasi West', 'Embakasi Central', 'Starehe', 'Makadara']},
    'Starehe': {'lat': -1.2833, 'lon': 36.8167, 
                'neighbors': ['Westlands', 'Kamukunji', 'Mathare', 'Makadara']},
    'Mathare': {'lat': -1.2600, 'lon': 36.8333, 
                'neighbors': ['Westlands', 'Starehe', 'Makadara']},
    'Makadara': {'lat': -1.2997, 'lon': 36.8408, 
                 'neighbors': ['Embakasi South', 'Kamukunji', 'Starehe', 'Mathare']}
}

subcounties = list(nairobi_data.keys())
adjacency = {sc: data['neighbors'] for sc, data in nairobi_data.items()}

print(f"\nNumber of sub-counties: {len(subcounties)}")
print(f"Number of adjacencies: {sum(len(n) for n in adjacency.values())}")

# ============ FIND MINIMUM COLORS NEEDED ============
print("\nFinding minimum number of colors required...")

def find_minimum_colors():
    """Find the smallest number of colors that works"""
    for num_colors in range(2, 8):
        color_names = [f'C{i}' for i in range(num_colors)]
        problem = Problem()
        
        for sc in subcounties:
            problem.addVariable(sc, color_names)
        
        for sc, neighbors in adjacency.items():
            for neighbor in neighbors:
                problem.addConstraint(lambda a, b: a != b, (sc, neighbor))
        
        solutions = problem.getSolutions()
        if solutions:
            return num_colors, color_names, solutions[0], len(solutions)
    return None, None, None, None

min_colors, color_names, coloring, num_solutions = find_minimum_colors()

print(f"\n✓ Minimum colors required: {min_colors}")
print(f"✓ Number of valid colorings found: {num_solutions}")

# Color palette based on minimum colors
color_palette = {
    'C0': '#FF6B6B',  # Red
    'C1': '#4ECDC4',  # Teal
    'C2': '#45B7D1',  # Blue
    'C3': '#96CEB4',  # Green
    'C4': '#FFEAA7',  # Yellow
    'C5': '#DDA0DD',  # Purple
}

color_names_map = {
    'C0': 'Red',
    'C1': 'Teal', 
    'C2': 'Blue',
    'C3': 'Green',
    'C4': 'Yellow',
    'C5': 'Purple'
}

# ============ PRINT SOLUTION ============
print("\n" + "=" * 50)
print("NAIROBI COLORING SOLUTION")
print("=" * 50)

for i in range(min_colors):
    color_code = f'C{i}'
    subcounty_list = [sc for sc, c in coloring.items() if c == color_code]
    color_name = color_names_map[color_code]
    print(f"\n{color_name} (Color {i+1}): {len(subcounty_list)} sub-counties")
    for sc in sorted(subcounty_list):
        print(f"  • {sc}")

# ============ VISUALIZATION ============
print("\nGenerating Nairobi map...")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 10))

# Plot 1: Geographic map (real GPS coordinates)
for sc, data in nairobi_data.items():
    color_code = coloring[sc]
    color_hex = color_palette[color_code]
    
    # Draw circle at actual GPS location
    circle = Circle((data['lon'], data['lat']), 0.008, 
                   facecolor=color_hex, edgecolor='black', linewidth=2, alpha=0.8)
    ax1.add_patch(circle)
    
    # Add label with background
    ax1.text(data['lon'], data['lat'], sc, ha='center', va='center', 
            fontsize=6, fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.8, edgecolor='none'))
    
    # Draw adjacency lines (neighbor connections)
    for neighbor in data['neighbors']:
        if neighbor in nairobi_data:
            n_data = nairobi_data[neighbor]
            ax1.plot([data['lon'], n_data['lon']], 
                    [data['lat'], n_data['lat']], 
                    'gray', linewidth=1, alpha=0.4, zorder=1, linestyle='--')

# Set map bounds (zoomed to Nairobi area)
ax1.set_xlim(36.70, 36.95)
ax1.set_ylim(-1.42, -1.20)
ax1.set_title(f'Nairobi Sub-counties Map\nReal GPS Coordinates from OpenStreetMap\n'
              f'Colored with {min_colors} colors (optimal solution)',
              fontsize=12, fontweight='bold')
ax1.set_xlabel('Longitude', fontsize=10)
ax1.set_ylabel('Latitude', fontsize=10)
ax1.grid(True, alpha=0.3, linestyle='--')

# Add legend for geographic map
legend_elements1 = []
for i in range(min_colors):
    color_code = f'C{i}'
    count = list(coloring.values()).count(color_code)
    color_name = color_names_map[color_code]
    legend_elements1.append(MPLPatch(facecolor=color_palette[color_code], 
                                     label=f'{color_name} ({count} sub-counties)', 
                                     alpha=0.8))
ax1.legend(handles=legend_elements1, loc='lower left', fontsize=8)

# Plot 2: Color assignment summary (grid view)
color_groups = {}
for sc, color in coloring.items():
    if color not in color_groups:
        color_groups[color] = []
    color_groups[color].append(sc)

y_pos = 0
for i in range(min_colors):
    color_code = f'C{i}'
    if color_code in color_groups:
        subcounty_list = sorted(color_groups[color_code])
        color_hex = color_palette[color_code]
        color_name = color_names_map[color_code]
        
        # Draw colored bar
        rect = FancyBboxPatch((0.1, y_pos), 0.8, 0.08, 
                              boxstyle="round,pad=0.02",
                              facecolor=color_hex, edgecolor='black', 
                              linewidth=1, alpha=0.7)
        ax2.add_patch(rect)
        
        # Add text
        text = f"{color_name}: {', '.join(subcounty_list)}"
        ax2.text(0.15, y_pos + 0.04, text, fontsize=7, va='center')
        
        y_pos += 0.1

ax2.set_xlim(0, 1)
ax2.set_ylim(0, y_pos + 0.05)
ax2.set_title('Color Assignment Summary\n(17 sub-counties grouped by color)', 
              fontsize=12, fontweight='bold')
ax2.axis('off')

plt.tight_layout()
plt.show()

# ============ VERIFICATION ============
print("\n" + "=" * 50)
print("VERIFICATION - Checking all adjacent sub-counties")
print("=" * 50)

violations = 0
total_constraints = 0
for sc, neighbors in adjacency.items():
    for neighbor in neighbors:
        total_constraints += 1
        if coloring[sc] == coloring[neighbor]:
            print(f"  ❌ VIOLATION: {sc:20} and {neighbor:20} both have color {coloring[sc]}")
            violations += 1
        else:
            print(f"  ✓ {sc:20} ≠ {neighbor:20} ({coloring[sc]} vs {coloring[neighbor]})")

print(f"\n✓ All constraints satisfied: {violations == 0}")

# ============ STATISTICS ============
print("\n" + "=" * 50)
print("STATISTICS")
print("=" * 50)
print(f"Total sub-counties:        {len(subcounties)}")
print(f"Total adjacencies:         {total_constraints}")
print(f"Minimum colors required:   {min_colors}")
print(f"Valid colorings found:     {num_solutions}")

# Color distribution
print("\nColor distribution:")
for i in range(min_colors):
    color_code = f'C{i}'
    count = list(coloring.values()).count(color_code)
    percentage = (count / len(subcounties)) * 100
    color_name = color_names_map[color_code]
    print(f"  {color_name}: {count} sub-counties ({percentage:.1f}%)")

# ============ SAVE SOLUTION ============
with open('nairobi_coloring_solution.txt', 'w', encoding='utf-8') as f:
    f.write("=" * 60 + "\n")
    f.write("NAIROBI SUB-COUNTIES COLORING SOLUTION\n")
    f.write("=" * 60 + "\n\n")
    f.write(f"Total sub-counties: {len(subcounties)}\n")
    f.write(f"Minimum colors required: {min_colors}\n")
    f.write(f"Valid colorings found: {num_solutions}\n\n")
    
    for i in range(min_colors):
        color_code = f'C{i}'
        subcounty_list = [sc for sc, c in coloring.items() if c == color_code]
        color_name = color_names_map[color_code]
        f.write(f"\n{color_name} (Color {i+1}):\n")
        for sc in sorted(subcounty_list):
            f.write(f"  - {sc}\n")
    
    f.write("\n" + "=" * 60 + "\n")
    f.write("ADJACENCY VERIFICATION\n")
    f.write("=" * 60 + "\n")
    for sc, neighbors in adjacency.items():
        f.write(f"\n{sc} is adjacent to:\n")
        for neighbor in neighbors:
            status = "✓ OK" if coloring[sc] != coloring[neighbor] else "✗ VIOLATION"
            f.write(f"  - {neighbor}: {status}\n")

print("\n✓ Solution saved to 'nairobi_coloring_solution.txt'")
print("\n" + "=" * 60)
print("NAIROBI MAP COMPLETE!")
print("=" * 60)