import math
from krita import *

# Mapping from pixel bounds in 64x64 sheet to 3D points defining the quad of each surface
surfaces = {
    (( 8, 0),(16, 8)): ((-4,-4,32),( 4,-4,32),( 4, 4,32),(-4, 4,32)), # Head - Top
    ((16, 0),(24, 8)): ((-4,-4,24),( 4,-4,24),( 4, 4,24),(-4, 4,24)), # Head - Bottom
    (( 0, 8),( 8,16)): ((-4,-4,32),(-4, 4,32),(-4, 4,24),(-4,-4,24)), # Head - Right
    (( 8, 8),(16,16)): ((-4, 4,32),( 4, 4,32),( 4, 4,24),(-4, 4,24)), # Head - Front
    ((16, 8),(24,16)): (( 4, 4,32),( 4,-4,32),( 4,-4,24),( 4, 4,24)), # Head - Left
    ((24, 8),(32,16)): (( 4,-4,32),(-4,-4,32),(-4,-4,24),( 4,-4,24)), # Head - Back
    ((20,16),(28,20)): ((-4,-2,24),( 4,-2,24),( 4, 2,24),(-4, 2,24)), # Body - Top
    ((28,16),(36,20)): ((-4,-2,12),( 4,-2,12),( 4, 2,12),(-4, 2,12)), # Body - Bottom
    ((16,20),(20,32)): ((-4,-2,24),(-4, 2,24),(-4, 2,12),(-4,-2,12)), # Body - Right
    ((20,20),(28,32)): ((-4, 2,24),( 4, 2,24),( 4, 2,12),(-4, 2,12)), # Body - Front
    ((28,20),(32,32)): (( 4, 2,24),( 4,-2,24),( 4,-2,12),( 4, 2,12)), # Body - Left
    ((32,20),(40,32)): (( 4,-2,24),(-4,-2,24),(-4,-2,12),( 4,-2,12)), # Body - Back
    ((44,16),(48,20)): ((-8,-2,24),(-4,-2,24),(-4, 2,24),(-8, 2,24)), # Right Arm - Top
    ((48,16),(52,20)): ((-8,-2,12),(-4,-2,12),(-4, 2,12),(-8, 2,12)), # Right Arm - Bottom
    ((40,20),(44,32)): ((-8,-2,24),(-8, 2,24),(-8, 2,12),(-8,-2,12)), # Right Arm - Right
    ((44,20),(48,32)): ((-8, 2,24),(-4, 2,24),(-4, 2,12),(-8, 2,12)), # Right Arm - Front
    ((48,20),(52,32)): ((-4, 2,24),(-4,-2,24),(-4,-2,12),(-4, 2,12)), # Right Arm - Left
    ((52,20),(56,32)): ((-4,-2,24),(-8,-2,24),(-8,-2,12),(-4,-2,12)), # Right Arm - Back
    (( 4,16),( 8,20)): ((-4,-2,12),( 0,-2,12),( 0, 2,12),(-4, 2,12)), # Right Leg - Top
    (( 8,16),(12,20)): ((-4,-2, 0),( 0,-2, 0),( 0, 2, 0),(-4, 2, 0)), # Right Leg - Bottom
    (( 0,20),( 4,32)): ((-4,-2,12),(-4, 2,12),(-4, 2, 0),(-4,-2, 0)), # Right Leg - Right
    (( 4,20),( 8,32)): ((-4, 2,12),( 0, 2,12),( 0, 2, 0),(-4, 2, 0)), # Right Leg - Front
    (( 8,20),(12,32)): (( 0, 2,12),( 0,-2,12),( 0,-2, 0),( 0, 2, 0)), # Right Leg - Left
    ((12,20),(16,32)): (( 0,-2,12),(-4,-2,12),(-4,-2, 0),( 0,-2, 0)), # Right Leg - Back
    ((36,48),(40,52)): (( 4,-2,24),( 8,-2,24),( 8, 2,24),( 4, 2,24)), # Left Arm - Top
    ((40,48),(44,52)): (( 4,-2,12),( 8,-2,12),( 8, 2,12),( 4, 2,12)), # Left Arm - Bottom
    ((32,52),(36,64)): (( 4,-2,24),( 4, 2,24),( 4, 2,12),( 4,-2,12)), # Left Arm - Right
    ((36,52),(40,64)): (( 4, 2,24),( 8, 2,24),( 8, 2,12),( 4, 2,12)), # Left Arm - Front
    ((40,52),(44,64)): (( 8, 2,24),( 8,-2,24),( 8,-2,12),( 8, 2,12)), # Left Arm - Left
    ((44,52),(48,64)): (( 8,-2,24),( 4,-2,24),( 4,-2,12),( 8,-2,12)), # Left Arm - Back
    ((20,48),(24,52)): (( 0,-2,12),( 4,-2,12),( 4, 2,12),( 0, 2,12)), # Left Leg - Top
    ((24,48),(28,52)): (( 0,-2, 0),( 4,-2, 0),( 4, 2, 0),( 0, 2, 0)), # Left Leg - Bottom
    ((16,52),(20,64)): (( 0,-2,12),( 0, 2,12),( 0, 2, 0),( 0,-2, 0)), # Left Leg - Right
    ((20,52),(24,64)): (( 0, 2,12),( 4, 2,12),( 4, 2, 0),( 0, 2, 0)), # Left Leg - Front
    ((24,52),(28,64)): (( 4, 2,12),( 4,-2,12),( 4,-2, 0),( 4, 2, 0)), # Left Leg - Left
    ((28,52),(32,64)): (( 4,-2,12),( 0,-2,12),( 0,-2, 0),( 4,-2, 0)), # Left Leg - Back
    ((40, 0),(48, 8)): ((-4.5,-4.5,32.5),( 4.5,-4.5,32.5),( 4.5, 4.5,32.5),(-4.5, 4.5,32.5)), # Hat - Top
    ((48, 0),(56, 8)): ((-4.5,-4.5,23.5),( 4.5,-4.5,23.5),( 4.5, 4.5,23.5),(-4.5, 4.5,23.5)), # Hat - Bottom
    ((32, 8),(40,16)): ((-4.5,-4.5,32.5),(-4.5, 4.5,32.5),(-4.5, 4.5,23.5),(-4.5,-4.5,23.5)), # Hat - Right
    ((40, 8),(48,16)): ((-4.5, 4.5,32.5),( 4.5, 4.5,32.5),( 4.5, 4.5,23.5),(-4.5, 4.5,23.5)), # Hat - Front
    ((48, 8),(56,16)): (( 4.5, 4.5,32.5),( 4.5,-4.5,32.5),( 4.5,-4.5,23.5),( 4.5, 4.5,23.5)), # Hat - Left
    ((56, 8),(64,16)): (( 4.5,-4.5,32.5),(-4.5,-4.5,32.5),(-4.5,-4.5,23.5),( 4.5,-4.5,23.5)), # Hat - Back
    ((20,32),(28,36)): ((-4.25,-2.25,24.25),( 4.25,-2.25,24.25),( 4.25, 2.25,24.25),(-4.25, 2.25,24.25)), # Jacket - Top
    ((28,32),(36,36)): ((-4.25,-2.25,12.25),( 4.25,-2.25,11.75),( 4.25, 2.25,11.75),(-4.25, 2.25,11.75)), # Jacket - Bottom
    ((16,36),(20,48)): ((-4.25,-2.25,24.25),(-4.25, 2.25,24.25),(-4.25, 2.25,11.75),(-4.25,-2.25,11.75)), # Jacket - Right
    ((20,36),(28,48)): ((-4.25, 2.25,24.25),( 4.25, 2.25,24.25),( 4.25, 2.25,11.75),(-4.25, 2.25,11.75)), # Jacket - Front
    ((28,36),(32,48)): (( 4.25, 2.25,24.25),( 4.25,-2.25,24.25),( 4.25,-2.25,11.75),( 4.25, 2.25,11.75)), # Jacket - Left
    ((32,36),(40,48)): (( 4.25,-2.25,24.25),(-4.25,-2.25,24.25),(-4.25,-2.25,11.75),( 4.25,-2.25,11.75)), # Jacket - Back
    ((44,32),(48,36)): ((-8.25,-2.25,24.25),(-3.75,-2.25,24.25),(-3.75, 2.25,24.25),(-8.25, 2.25,24.25)), # Right Sleeve - Top
    ((48,32),(52,36)): ((-8.25,-2.25,11.75),(-3.75,-2.25,11.75),(-3.75, 2.25,11.75),(-8.25, 2.25,11.75)), # Right Sleeve - Bottom
    ((40,36),(44,48)): ((-8.25,-2.25,24.25),(-8.25, 2.25,24.25),(-8.25, 2.25,11.75),(-8.25,-2.25,11.75)), # Right Sleeve - Right
    ((44,36),(48,48)): ((-8.25, 2.25,24.25),(-3.75, 2.25,24.25),(-3.75, 2.25,11.75),(-8.25, 2.25,11.75)), # Right Sleeve - Front
    ((48,36),(52,48)): ((-3.75, 2.25,24.25),(-3.75,-2.25,24.25),(-3.75,-2.25,11.75),(-3.75, 2.25,11.75)), # Right Sleeve - Left
    ((52,36),(56,48)): ((-3.75,-2.25,24.25),(-8.25,-2.25,24.25),(-8.25,-2.25,11.75),(-3.75,-2.25,11.75)), # Right Sleeve - Back
    (( 4,32),( 8,36)): ((-4.25,-2.25,12.25),( 0.25,-2.25,12.25),( 0.25, 2.25,12.25),(-4.25, 2.25,12.25)), # Right Pant - Top
    (( 8,32),(12,36)): ((-4.25,-2.25,-0.25),( 0.25,-2.25,-0.25),( 0.25, 2.25,-0.25),(-4.25, 2.25,-0.25)), # Right Pant - Bottom
    (( 0,36),( 4,48)): ((-4.25,-2.25,12.25),(-4.25, 2.25,12.25),(-4.25, 2.25,-0.25),(-4.25,-2.25,-0.25)), # Right Pant - Right
    (( 4,36),( 8,48)): ((-4.25, 2.25,12.25),( 0.25, 2.25,12.25),( 0.25, 2.25,-0.25),(-4.25, 2.25,-0.25)), # Right Pant - Front
    (( 8,36),(12,48)): (( 0.25, 2.25,12.25),( 0.25,-2.25,12.25),( 0.25,-2.25,-0.25),( 0.25, 2.25,-0.25)), # Right Pant - Left
    ((12,36),(16,48)): (( 0.25,-2.25,12.25),(-4.25,-2.25,12.25),(-4.25,-2.25,-0.25),( 0.25,-2.25,-0.25)), # Right Pant - Back
    ((52,48),(56,52)): (( 3.75,-2.25,24.25),( 8.25,-2.25,24.25),( 8.25, 2.25,24.25),( 3.75, 2.25,24.25)), # Left Sleeve - Top
    ((56,48),(60,52)): (( 3.75,-2.25,11.75),( 8.25,-2.25,11.75),( 8.25, 2.25,11.75),( 3.75, 2.25,11.75)), # Left Sleeve - Bottom
    ((48,52),(52,64)): (( 3.75,-2.25,24.25),( 3.75, 2.25,24.25),( 3.75, 2.25,11.75),( 3.75,-2.25,11.75)), # Left Sleeve - Right
    ((52,52),(56,64)): (( 3.75, 2.25,24.25),( 8.25, 2.25,24.25),( 8.25, 2.25,11.75),( 3.75, 2.25,11.75)), # Left Sleeve - Front
    ((56,52),(60,64)): (( 8.25, 2.25,24.25),( 8.25,-2.25,24.25),( 8.25,-2.25,11.75),( 8.25, 2.25,11.75)), # Left Sleeve - Left
    ((60,52),(64,64)): (( 8.25,-2.25,24.25),( 3.75,-2.25,24.25),( 3.75,-2.25,11.75),( 8.25,-2.25,11.75)), # Left Sleeve - Back
    (( 4,48),( 8,52)): ((-0.25,-2.25,12.25),( 4.25,-2.25,12.25),( 4.25, 2.25,12.25),(-0.25, 2.25,12.25)), # Left Pant - Top
    (( 8,48),(12,52)): ((-0.25,-2.25,-0.25),( 4.25,-2.25,-0.25),( 4.25, 2.25,-0.25),(-0.25, 2.25,-0.25)), # Left Pant - Bottom
    (( 0,52),( 4,64)): ((-0.25,-2.25,12.25),(-0.25, 2.25,12.25),(-0.25, 2.25,-0.25),(-0.25,-2.25,-0.25)), # Left Pant - Right
    (( 4,52),( 8,64)): ((-0.25, 2.25,12.25),( 4.25, 2.25,12.25),( 4.25, 2.25,-0.25),(-0.25, 2.25,-0.25)), # Left Pant - Front
    (( 8,52),(12,64)): (( 4.25, 2.25,12.25),( 4.25,-2.25,12.25),( 4.25,-2.25,-0.25),( 4.25, 2.25,-0.25)), # Left Pant - Left
    ((12,52),(16,64)): (( 4.25,-2.25,12.25),(-0.25,-2.25,12.25),(-0.25,-2.25,-0.25),( 4.25,-2.25,-0.25)), # Left Pant - Back
}

# Multiply point by scalar
def mult_point(scalar, point):
    return tuple(scalar * point[i] for i in range(len(point)))
    
# Sum points in list
def sum_points(points):
    return tuple(sum(x) for x in zip(*points))

# Clamp value between min and max
def clamp(val, min_val, max_val):
    if val < min_val:
        return min_val
    elif val > max_val:
        return max_val
    return val

# Convert OKLCH color space to sRGB
def oklch_to_srgb(oklch):
    L, C, H_rad, A = oklch[0], oklch[1], math.radians(oklch[2]), oklch[3]
    a, b = C * math.cos(H_rad), C * math.sin(H_rad)
    
    # OKLab to Linear LMS
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    
    # Linear LMS to Linear sRGB
    r_lin =  4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g_lin = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    b_lin = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    
    # Apply sRGB gamma transfer
    rgb = [12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1.0 / 2.4)) - 0.055 for c in (r_lin, g_lin, b_lin)]
    
    # Return clamped, integer color
    return tuple(round(clamp(c, 0.0, 1.0) * 255) for c in rgb + [A])


# Map uv to point in quad with bilinear interpolation
def map_uv(u, v, bounds):
    return sum_points([
              mult_point((1-u) * (1-v), bounds[0]),
              mult_point(u     * (1-v), bounds[1]),
              mult_point(u     * v,     bounds[2]),
              mult_point((1-u) * v,     bounds[3]),
    ])

# Get 3D bounds of pixel from surface map
def get_pixel_bounds(x, y):
    for bounds2d, bounds3d in surfaces.items():
        u = (x - bounds2d[0][0]) / (bounds2d[1][0] - bounds2d[0][0])
        v = (y - bounds2d[0][1]) / (bounds2d[1][1] - bounds2d[0][1])
        # Check if uv is within bounds
        if 0 <= u and u < 1 and 0 <= v and v < 1:
            width, height = abs(bounds2d[1][0] - bounds2d[0][0]), abs(bounds2d[1][1] - bounds2d[0][1])
            # Map uv to 3D bounds to find pixel bounds
            return (
                    map_uv(u,         v,          bounds3d),
                    map_uv(u+1/width, v,          bounds3d),
                    map_uv(u+1/width, v+1/height, bounds3d),
                    map_uv(u,         v+1/height, bounds3d),
            )
            

# Point shader with a rainbow pattern
def shader_rainbow(point):
    x, y, z = point[0]/1.5, point[1]/1.5, point[2]/1.5
    hue = 360 * (math.cos(x/9)*math.sin(y/21) + math.cos(y/8)*math.sin(z/15) + math.cos(z/11)*math.sin(x/18))
    return (0.75, 0.125, hue, 1)

# Point shader with a dark pattern
def shader_dark(point):
    brightness = math.sin(0.25*(point[0]-point[1])) + math.sin(0.333*(point[1]+point[2])) + math.sin(0.2*(point[2]-point[0]))
    brightness = ((brightness + 10)/32)**2 * 6.5
    return (0.04 + 0.175 * brightness, 0.025, 280, 1)

def flat_shader(bounds):
    # Choose point shader for layer
    point_shader = shader_dark
    
    # Render shader at four points across bounds and average them
    points = [mult_point(0.125, sum_points([bounds[j] if i == j else mult_point(5, bounds[j]) for j in range(len(bounds))])) for i in range(4)]
    colors = [point_shader(point) for point in points]
    return oklch_to_srgb(mult_point(0.25, sum_points(colors)))

# Mask tracing intersection with a gyroid after the following transformation matrix is applied:
#     [ x' ]          [  1    -0.5   1   ]   [ x ]
#     [ y' ] = 0.25 * [ -0.5   1     0.5 ] * [ y ]
#     [ z' ]          [ -1     0.5   1   ]   [ z ]
def gyroid_mask(point):
    x =  0.250 * point[0] - 0.125 * point[1] + 0.250 * point[2] + 0.5
    y = -0.125 * point[0] + 0.250 * point[1] + 0.125 * point[2] + 0.5
    z = -0.250 * point[0] + 0.125 * point[1] + 0.250 * point[2] + 0.5
    
    gyr = math.cos(x) * math.sin(y) + math.cos(y) * math.sin(z) + math.cos(z) * math.sin(x)
    return abs(gyr) <= 0.5
    
def layered_shader(bounds):
    # Choose point shader for layers and a mask to blend between them
    lower_layer = shader_dark
    upper_layer = shader_rainbow
    mask = gyroid_mask
    
    # Render layers at four points accross bounds for antialiasing
    points = [mult_point(0.125, sum_points([bounds[j] if i == j else mult_point(5, bounds[j]) for j in range(len(bounds))])) for i in range(4)]
    lower_colors = [lower_layer(point) for point in points]
    upper_colors = [upper_layer(point) for point in points]
    points_inside = sum([1 for point in points if mask(point)])
    
    # Average colors for each layer then mix layers together
    lower_color = oklch_to_srgb(mult_point(0.25, sum_points(lower_colors)))
    upper_color = oklch_to_srgb(mult_point(0.25, sum_points(upper_colors)))
    return sum_points([mult_point(points_inside / 4, upper_color), mult_point(1 - points_inside / 4, lower_color)])

def quad_shader(bounds):
    # Choose whether to render as flat or layered
    layered = True
    return layered_shader(bounds) if layered else flat_shader(bounds)


def generator():
    app = Krita.instance()
    doc = app.activeDocument()
    
    # Create new document if active document is not 64x64 or does not exist
    if doc is None or doc.width() != 64 or doc.height() != 64:
        doc = app.createDocument(64, 64, "Minecraft Skin", "RGBA", "U8", "", 72.0)
        app.activeWindow().addView(doc)
    
    # Create new layer
    layer = doc.createNode("Skin Layer", "paintlayer")
    doc.rootNode().addChildNode(layer, None)
    
    # Create pixel data buffer for writing to layer
    width, height = 64, 64
    buffer = bytearray(width * height * 4)
    
    for v in range(height):
        for u in range(width):
            
            # Map pixel in raster layer to 3D position on skin
            bounds = get_pixel_bounds(u, v)
            if bounds:
                
                # Run shader with 3D bounds of pixel
                r,g,b,a = quad_shader(bounds)
                loc = (v * width + u) * 4
        
                buffer[loc + 0] = int(b)
                buffer[loc + 1] = int(g)
                buffer[loc + 2] = int(r)
                buffer[loc + 3] = int(a)
    
    layer.setPixelData(bytes(buffer), 0, 0, width, height)
    doc.refreshProjection()
    print("Minecraft skin layer generated.")

generator()