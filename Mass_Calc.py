import math

def vessel_mass(D,h,thickness,density):
    surface_area = math.pi * D * h + 2 * math.pi * (D/2)**2
    volume = surface_area * thickness
    mass = volume * density
    return mass

def mass_corrector(V,thickness,density):
    """
    Use assumption of h = 2D to find
    """
    D = (V/(2*math.pi))**(1/3)
    h = 2 * D
    return vessel_mass(D,h,thickness,density)

if __name__ == "__main__":
    density = 7930
    V = 2482378/density
    thickness = 0.1
    print(mass_corrector(V,thickness,density))