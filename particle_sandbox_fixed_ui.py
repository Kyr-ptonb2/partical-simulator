"""
Ultimate Particle Physics Sandbox - Pressure-Temperature Control
Version 3.0 (Fixed UI, Resizable)

WINDOW SIZE ADJUSTMENT:
To change the window size, edit the WIDTH and HEIGHT values below (lines ~20-21).
Recommended sizes:
- Small screens (laptops): WIDTH=1000, HEIGHT=600
- Medium screens: WIDTH=1200, HEIGHT=700 (default)
- Large screens: WIDTH=1400, HEIGHT=900
- Ultra-wide: WIDTH=1600, HEIGHT=900

You can also resize the window by dragging its edges while running!
"""

import pygame
import random
import math
from enum import Enum
from collections import defaultdict

# Initialize Pygame
pygame.init()

# Constants - Adjustable window size
WIDTH, HEIGHT = 1200, 700  # Default window size (adjustable)
FPS = 60

# You can change these values to fit your screen:
# Small screens: WIDTH, HEIGHT = 1000, 600
# Medium screens: WIDTH, HEIGHT = 1200, 700
# Large screens: WIDTH, HEIGHT = 1400, 900
# Ultra-wide: WIDTH, HEIGHT = 1600, 900

# Ideal Gas Constant (simplified for simulation)
R_CONSTANT = 8.314  # J/(mol·K)

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 100, 255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
ORANGE = (255, 165, 0)
PURPLE = (147, 51, 234)
LIGHT_BLUE = (135, 206, 250)
DARK_RED = (139, 0, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (40, 40, 40)
UI_BG = (20, 20, 30)

class ParticleType(Enum):
    """Different types of particles with unique properties"""
    ELECTRON = 1
    PROTON = 2
    NEUTRON = 3
    PHOTON = 4
    GAS = 5
    LIQUID = 6
    SOLID = 7

class PressureZone:
    """Represents a pressure measurement zone"""
    def __init__(self, x, y, width, height, name="Zone"):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.name = name
        self.particle_count = 0
        self.total_momentum = 0
        self.pressure = 0  # Pascal
        self.avg_temperature = 0
        self.volume = (width * height) / 10000  # Convert pixels² to m² (simplified)
        
    def contains(self, px, py):
        """Check if a point is inside this zone"""
        return (self.x <= px <= self.x + self.width and 
                self.y <= py <= self.y + self.height)
    
    def calculate_pressure(self, particles):
        """Calculate pressure using ideal gas law: PV = nRT"""
        particles_in_zone = [p for p in particles if self.contains(p.x, p.y)]
        self.particle_count = len(particles_in_zone)
        
        if self.particle_count == 0:
            self.pressure = 0
            self.avg_temperature = 0
            self.total_momentum = 0
            return
        
        # Calculate average temperature
        self.avg_temperature = sum(p.temperature for p in particles_in_zone) / self.particle_count
        
        # Calculate total momentum (for collision-based pressure)
        self.total_momentum = sum(p.get_speed() * p.mass for p in particles_in_zone)
        
        # Ideal Gas Law: P = nRT/V
        n = self.particle_count / 100  # Simplified mole count
        
        # P = nRT/V
        if self.volume > 0:
            self.pressure = (n * R_CONSTANT * self.avg_temperature) / self.volume
        else:
            self.pressure = 0
    
    def get_temperature_for_target_pressure(self, target_pressure):
        """Calculate required temperature for a target pressure: T = PV/(nR)"""
        if self.particle_count == 0:
            return 300  # Default
        
        n = self.particle_count / 100
        if n > 0:
            return (target_pressure * self.volume) / (n * R_CONSTANT)
        return 300
    
    def get_pressure_for_temperature(self, temperature):
        """Calculate pressure for a given temperature: P = nRT/V"""
        if self.particle_count == 0:
            return 0
        
        n = self.particle_count / 100
        if self.volume > 0:
            return (n * R_CONSTANT * temperature) / self.volume
        return 0
    
    def draw(self, screen, font):
        """Draw the pressure zone with compact info inside top area"""
        # Draw zone border
        color = YELLOW if self.particle_count > 0 else GRAY
        pygame.draw.rect(screen, color, (self.x, self.y, self.width, self.height), 2)
        
        # Draw compact info inside zone at top
        info_texts = [
            f"{self.name}: {self.particle_count}p | {self.avg_temperature:.0f}K | {self.pressure:.1f}Pa",
        ]
        
        y_offset = self.y + 5
        for text in info_texts:
            surface = font.render(text, True, color)
            screen.blit(surface, (self.x + 5, y_offset))
            y_offset += 18

class Particle:
    """Enhanced particle with mass, temperature, charge, and type"""
    
    TYPE_PROPERTIES = {
        ParticleType.ELECTRON: (0.1, -1.0, BLUE, 2, 15, 0.95),
        ParticleType.PROTON: (10.0, 1.0, RED, 4, 5, 0.90),
        ParticleType.NEUTRON: (10.0, 0.0, WHITE, 4, 5, 0.90),
        ParticleType.PHOTON: (0.01, 0.0, YELLOW, 1, 20, 0.99),
        ParticleType.GAS: (0.5, 0.0, CYAN, 2, 12, 0.98),
        ParticleType.LIQUID: (2.0, 0.0, LIGHT_BLUE, 3, 8, 0.85),
        ParticleType.SOLID: (5.0, 0.0, (128, 128, 128), 5, 3, 0.70),
    }
    
    def __init__(self, x, y, vx=0, vy=0, particle_type=ParticleType.GAS, temperature=300):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.type = particle_type
        self.temperature = temperature
        
        props = self.TYPE_PROPERTIES[particle_type]
        self.mass = props[0]
        self.charge = props[1]
        self.base_color = props[2]
        self.radius = props[3]
        self.max_speed = props[4]
        self.viscosity = props[5]
        
        self.life = 255
        self.age = 0
        
    def get_color(self):
        """Color changes based on temperature"""
        if self.type == ParticleType.GAS:
            temp_factor = min(max((self.temperature - 200) / 800, 0.0), 1.0)
            r = max(0, min(255, int(255 * temp_factor)))
            g = max(0, min(255, int(100)))
            b = max(0, min(255, int(255 * (1 - temp_factor))))
            return (r, g, b)
        return self.base_color
    
    def get_kinetic_energy(self):
        """Calculate kinetic energy: KE = 0.5 * m * v²"""
        speed_squared = self.vx**2 + self.vy**2
        return 0.5 * self.mass * speed_squared
    
    def get_speed(self):
        """Get current speed magnitude"""
        return math.sqrt(self.vx**2 + self.vy**2)
    
    def apply_force(self, fx, fy):
        """Apply force using F = ma"""
        if self.mass > 0:
            ax = fx / self.mass
            ay = fy / self.mass
            self.vx += ax
            self.vy += ay
    
    def apply_temperature_effect(self, ambient_temp, dt=0.1):
        """Temperature affects particle behavior"""
        temp_diff = ambient_temp - self.temperature
        self.temperature += temp_diff * 0.01
        
        if self.type in [ParticleType.GAS, ParticleType.LIQUID]:
            thermal_factor = self.temperature / 1000.0
            self.vx += random.uniform(-1, 1) * thermal_factor
            self.vy += random.uniform(-1, 1) * thermal_factor
    
    def update(self, gravity, attractors, repellers, charges, bounds=True, 
               ambient_temp=300, pressure_zones_force=None, sim_width=WIDTH, sim_height=HEIGHT):
        
        self.age += 1
        
        gravity_force = self.mass * gravity
        self.vy += gravity_force / self.mass if self.mass > 0 else 0
        
        for attractor in attractors:
            dx = attractor[0] - self.x
            dy = attractor[1] - self.y
            dist = math.sqrt(dx**2 + dy**2)
            if dist > 1:
                force = attractor[2] / (dist**2)
                self.apply_force((dx / dist) * force, (dy / dist) * force)
        
        for repeller in repellers:
            dx = self.x - repeller[0]
            dy = self.y - repeller[1]
            dist = math.sqrt(dx**2 + dy**2)
            if dist > 1:
                force = repeller[2] / (dist**2)
                self.apply_force((dx / dist) * force, (dy / dist) * force)
        
        if self.charge != 0:
            for charge in charges:
                dx = charge[0] - self.x
                dy = charge[1] - self.y
                dist = math.sqrt(dx**2 + dy**2)
                if dist > 1:
                    # Coulomb's Law: F = k * q1 * q2 / r²
                    # Positive product (same charges) = repulsion
                    # Negative product (opposite charges) = attraction
                    force_magnitude = abs(self.charge * charge[2] * charge[3]) / (dist**2)
                    
                    # If charges have same sign, repel (push away)
                    # If charges have opposite sign, attract (pull toward)
                    if self.charge * charge[2] > 0:
                        # Same sign - repel (force away from charge point)
                        self.apply_force(-(dx / dist) * force_magnitude, -(dy / dist) * force_magnitude)
                    else:
                        # Opposite sign - attract (force toward charge point)
                        self.apply_force((dx / dist) * force_magnitude, (dy / dist) * force_magnitude)
        
        self.apply_temperature_effect(ambient_temp)
        
        if pressure_zones_force:
            for zone in pressure_zones_force:
                zx, zy, radius, strength = zone
                dx = self.x - zx
                dy = self.y - zy
                dist = math.sqrt(dx**2 + dy**2)
                if dist < radius and dist > 1:
                    pressure_force = strength * (1 - dist / radius)
                    self.apply_force((dx / dist) * pressure_force, 
                                   (dy / dist) * pressure_force)
        
        drag = 1.0 - (1.0 - self.viscosity) * 0.1
        self.vx *= drag
        self.vy *= drag
        
        speed = self.get_speed()
        if speed > self.max_speed:
            scale = self.max_speed / speed
            self.vx *= scale
            self.vy *= scale
        
        self.x += self.vx
        self.y += self.vy
        
        if bounds:
            if self.x <= self.radius or self.x >= sim_width - self.radius:
                self.vx *= -0.8
                self.x = max(self.radius, min(sim_width - self.radius, self.x))
            if self.y <= self.radius or self.y >= sim_height - self.radius:
                self.vy *= -0.8
                self.y = max(self.radius, min(sim_height - self.radius, self.y))
    
    def draw(self, screen, show_vectors=False):
        """Draw particle with optional velocity vector"""
        color = self.get_color()
        pygame.draw.circle(screen, color, (int(self.x), int(self.y)), self.radius)
        
        if show_vectors and self.get_speed() > 0.5:
            end_x = int(self.x + self.vx * 3)
            end_y = int(self.y + self.vy * 3)
            pygame.draw.line(screen, color, (int(self.x), int(self.y)), 
                           (end_x, end_y), 1)
        
        if self.charge != 0:
            sign_color = RED if self.charge > 0 else BLUE
            sign_radius = self.radius + 2
            pygame.draw.circle(screen, sign_color, 
                             (int(self.x), int(self.y)), sign_radius, 1)
    
    def is_alive(self):
        return (0 <= self.x <= WIDTH and 0 <= self.y <= HEIGHT and 
                self.age < 5000)

class ParticleSystem:
    """Enhanced particle system with pressure-temperature relationships"""
    
    def __init__(self, sim_width, sim_height):
        self.sim_width = sim_width
        self.sim_height = sim_height
        self.particles = []
        self.attractors = []
        self.repellers = []
        self.charges = []
        self.pressure_zones_force = []
        self.pressure_measurement_zones = []
        
        self.gravity = 0.1
        self.ambient_temperature = 300
        self.target_pressure = 500.0
        self.mode = "gas"
        self.current_type = ParticleType.GAS
        self.paused = False
        self.show_vectors = False
        self.show_stats = True
        
        # Statistics
        self.total_energy = 0
        self.avg_temperature = 0
        self.total_mass = 0
        self.system_pressure = 0
        
        # Create default pressure measurement zones
        self.create_default_zones()
        
    def create_default_zones(self):
        """Create default pressure measurement zones"""
        # Make zones scale with window size (20% of sim width, max 300px)
        zone_width = min(300, int(self.sim_width * 0.25))
        zone_height = min(400, int(self.sim_height * 0.45))
        margin = int(self.sim_width * 0.04)  # 4% margin
        
        # Left zone
        self.pressure_measurement_zones.append(
            PressureZone(margin, 100, zone_width, zone_height, "Zone A")
        )
        # Right zone
        self.pressure_measurement_zones.append(
            PressureZone(self.sim_width - zone_width - margin, 100, zone_width, zone_height, "Zone B")
        )
    
    def add_particle(self, x, y, vx=0, vy=0, particle_type=None, temperature=None):
        if particle_type is None:
            particle_type = self.current_type
        if temperature is None:
            temperature = self.ambient_temperature
        self.particles.append(Particle(x, y, vx, vy, particle_type, temperature))
    
    def add_attractor(self, x, y, strength=100):
        self.attractors.append([x, y, strength])
    
    def add_repeller(self, x, y, strength=100):
        self.repellers.append([x, y, strength])
    
    def add_charge(self, x, y, charge, strength=50):
        self.charges.append([x, y, charge, strength])
    
    def add_pressure_zone_force(self, x, y, radius=100, strength=5):
        """Add a pressure force zone"""
        self.pressure_zones_force.append([x, y, radius, strength])
    
    def adjust_temperature_for_pressure(self, zone_index, target_pressure):
        """Adjust temperature to achieve target pressure in a zone"""
        if 0 <= zone_index < len(self.pressure_measurement_zones):
            zone = self.pressure_measurement_zones[zone_index]
            required_temp = zone.get_temperature_for_target_pressure(target_pressure)
            
            for particle in self.particles:
                if zone.contains(particle.x, particle.y):
                    particle.temperature = required_temp
            
            return required_temp
        return None
    
    def adjust_pressure_for_temperature(self, zone_index, target_temperature):
        """Calculate what pressure would be at given temperature"""
        if 0 <= zone_index < len(self.pressure_measurement_zones):
            zone = self.pressure_measurement_zones[zone_index]
            return zone.get_pressure_for_temperature(target_temperature)
        return 0
    
    def spawn_explosion(self, x, y, particle_type=ParticleType.GAS, temp=1000):
        num_particles = 40
        for _ in range(num_particles):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(3, 10)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            self.add_particle(x, y, vx, vy, particle_type, temp)
    
    def spawn_fountain(self, x, y):
        for _ in range(5):
            vx = random.uniform(-2, 2)
            vy = random.uniform(-10, -5)
            self.add_particle(x, y, vx, vy)
    
    def spawn_spray(self, x, y):
        num = 3
        for _ in range(num):
            angle = random.uniform(-math.pi/4, -3*math.pi/4)
            speed = random.uniform(3, 7)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            self.add_particle(x, y, vx, vy)
    
    def spawn_plasma(self, x, y):
        for _ in range(10):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(2, 6)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            ptype = random.choice([ParticleType.ELECTRON, ParticleType.PROTON])
            self.add_particle(x, y, vx, vy, ptype, 5000)
    
    def calculate_statistics(self):
        """Calculate system statistics"""
        if not self.particles:
            self.total_energy = 0
            self.avg_temperature = self.ambient_temperature
            self.total_mass = 0
            self.system_pressure = 0
            return
        
        total_ke = sum(p.get_kinetic_energy() for p in self.particles)
        total_temp = sum(p.temperature for p in self.particles)
        total_mass = sum(p.mass for p in self.particles)
        
        self.total_energy = total_ke
        self.avg_temperature = total_temp / len(self.particles)
        self.total_mass = total_mass
        
        if self.pressure_measurement_zones:
            avg_pressure = sum(z.pressure for z in self.pressure_measurement_zones) / len(self.pressure_measurement_zones)
            self.system_pressure = avg_pressure
    
    def update(self):
        if self.paused:
            return
        
        for particle in self.particles[:]:
            particle.update(self.gravity, self.attractors, self.repellers, 
                          self.charges, ambient_temp=self.ambient_temperature,
                          pressure_zones_force=self.pressure_zones_force,
                          sim_width=self.sim_width, sim_height=self.sim_height)
            
            if not particle.is_alive():
                self.particles.remove(particle)
        
        self.handle_collisions()
        
        for zone in self.pressure_measurement_zones:
            zone.calculate_pressure(self.particles)
        
        if len(self.particles) > 2000:
            self.particles = self.particles[-2000:]
        
        self.calculate_statistics()
    
    def handle_collisions(self):
        """Simple particle-particle collision detection and response"""
        for i, p1 in enumerate(self.particles):
            for p2 in self.particles[i+1:]:
                dx = p2.x - p1.x
                dy = p2.y - p1.y
                dist = math.sqrt(dx**2 + dy**2)
                min_dist = p1.radius + p2.radius
                
                if dist < min_dist and dist > 0:
                    nx = dx / dist
                    ny = dy / dist
                    
                    dvx = p1.vx - p2.vx
                    dvy = p1.vy - p2.vy
                    dvn = dvx * nx + dvy * ny
                    
                    if dvn > 0:
                        continue
                    
                    impulse = 2 * dvn / (p1.mass + p2.mass)
                    
                    p1.vx -= impulse * p2.mass * nx
                    p1.vy -= impulse * p2.mass * ny
                    p2.vx += impulse * p1.mass * nx
                    p2.vy += impulse * p1.mass * ny
                    
                    overlap = min_dist - dist
                    p1.x -= nx * overlap * 0.5
                    p1.y -= ny * overlap * 0.5
                    p2.x += nx * overlap * 0.5
                    p2.y += ny * overlap * 0.5
                    
                    avg_temp = (p1.temperature + p2.temperature) / 2
                    p1.temperature += (avg_temp - p1.temperature) * 0.1
                    p2.temperature += (avg_temp - p2.temperature) * 0.1
    
    def draw(self, screen):
        """Draw all elements"""
        for zone in self.pressure_zones_force:
            pygame.draw.circle(screen, (100, 50, 50), 
                             (int(zone[0]), int(zone[1])), int(zone[2]), 2)
        
        for attractor in self.attractors:
            pygame.draw.circle(screen, GREEN, 
                             (int(attractor[0]), int(attractor[1])), 10, 2)
            pygame.draw.circle(screen, GREEN, 
                             (int(attractor[0]), int(attractor[1])), 20, 1)
        
        for repeller in self.repellers:
            pygame.draw.circle(screen, RED, 
                             (int(repeller[0]), int(repeller[1])), 10, 2)
            pygame.draw.circle(screen, RED, 
                             (int(repeller[0]), int(repeller[1])), 20, 1)
        
        for charge in self.charges:
            color = RED if charge[2] > 0 else BLUE
            symbol = "+" if charge[2] > 0 else "-"
            pygame.draw.circle(screen, color, 
                             (int(charge[0]), int(charge[1])), 15, 2)
            font = pygame.font.Font(None, 24)
            text = font.render(symbol, True, color)
            screen.blit(text, (int(charge[0]) - 5, int(charge[1]) - 10))
        
        for particle in self.particles:
            particle.draw(screen, self.show_vectors)
    
    def clear_particles(self):
        self.particles.clear()
    
    def clear_forces(self):
        self.attractors.clear()
        self.repellers.clear()
        self.charges.clear()
        self.pressure_zones_force.clear()

def draw_ui_panel(screen, system, font, small_font, screen_width, screen_height):
    """Draw organized UI panel on the right side"""
    # Make UI panel width proportional (20% of width, min 250, max 350)
    panel_width = max(250, min(350, int(screen_width * 0.2)))
    panel_x = screen_width - panel_width
    panel_y = 0
    panel_height = screen_height
    
    # Draw panel background
    pygame.draw.rect(screen, UI_BG, (panel_x, panel_y, panel_width, panel_height))
    pygame.draw.line(screen, GRAY, (panel_x, 0), (panel_x, HEIGHT), 2)
    
    y = 15
    
    # Calculate responsive spacing based on height
    title_space = max(30, int(screen_height * 0.039))
    stat_space = max(18, int(screen_height * 0.022))
    section_space = max(16, int(screen_height * 0.019))
    
    # Title
    title = font.render("CONTROLS", True, CYAN)
    screen.blit(title, (panel_x + 10, y))
    y += title_space
    
    # Statistics Section
    pygame.draw.line(screen, DARK_GRAY, (panel_x + 10, y), (panel_x + 290, y), 1)
    y += 5
    
    stats = [
        ("STATISTICS", YELLOW),
        (f"Particles: {len(system.particles)}", WHITE),
        (f"Type: {system.current_type.name}", WHITE),
        (f"Gravity: {system.gravity:.2f}", WHITE),
        (f"Ambient T: {system.ambient_temperature:.0f}K", WHITE),
        (f"Avg T: {system.avg_temperature:.0f}K", WHITE),
        (f"Avg P: {system.system_pressure:.1f}Pa", WHITE),
        (f"Mass: {system.total_mass:.1f}", WHITE),
        (f"Energy: {system.total_energy:.1f}", WHITE),
    ]
    
    for text, color in stats:
        surface = small_font.render(text, True, color)
        screen.blit(surface, (panel_x + 10, y))
        y += stat_space
    
    y += 5
    pygame.draw.line(screen, DARK_GRAY, (panel_x + 10, y), (panel_x + 290, y), 1)
    y += 10
    
    # Pressure-Temp Section
    section = small_font.render("PRESSURE-TEMP", True, ORANGE)
    screen.blit(section, (panel_x + 10, y))
    y += 20
    
    pt_controls = [
        f"Target P: {system.target_pressure:.0f}Pa",
        "5/6: Adjust target P",
        "1: Zone A->Target P",
        "2: Show Zone A P at T",
        "3: Zone B->Target P",
        "4: Show Zone B P at T",
    ]
    
    for text in pt_controls:
        surface = small_font.render(text, True, WHITE)
        screen.blit(surface, (panel_x + 10, y))
        y += section_space
    
    y += 5
    pygame.draw.line(screen, DARK_GRAY, (panel_x + 10, y), (panel_x + 290, y), 1)
    y += 10
    
    # Particle Types
    section = small_font.render("PARTICLE TYPES", True, GREEN)
    screen.blit(section, (panel_x + 10, y))
    y += 20
    
    types = [
        "Q: Electron  W: Proton",
        "E: Neutron   R: Photon",
        "T: Gas       Y: Liquid",
        "U: Solid",
    ]
    
    for text in types:
        surface = small_font.render(text, True, WHITE)
        screen.blit(surface, (panel_x + 10, y))
        y += section_space
    
    y += 5
    pygame.draw.line(screen, DARK_GRAY, (panel_x + 10, y), (panel_x + 290, y), 1)
    y += 10
    
    # Mouse Controls
    section = small_font.render("MOUSE", True, MAGENTA)
    screen.blit(section, (panel_x + 10, y))
    y += 20
    
    mouse = [
        "LEFT: Spawn particles",
        "RIGHT: Attractor",
        "MIDDLE: Repeller",
        "SHIFT+L: +Charge",
        "CTRL+L: -Charge",
        "ALT+L: Pressure zone",
    ]
    
    for text in mouse:
        surface = small_font.render(text, True, WHITE)
        screen.blit(surface, (panel_x + 10, y))
        y += section_space
    
    y += 5
    pygame.draw.line(screen, DARK_GRAY, (panel_x + 10, y), (panel_x + 290, y), 1)
    y += 10
    
    # Keyboard Controls
    section = small_font.render("KEYBOARD", True, CYAN)
    screen.blit(section, (panel_x + 10, y))
    y += 20
    
    keyboard = [
        "F: Explosion",
        "P: Plasma burst",
        "G: Toggle gravity",
        "V: Toggle vectors",
        "[/]: Temp ±100K",
        "C: Clear particles",
        "X: Clear forces",
        "SPACE: Pause",
        "ESC: Quit",
    ]
    
    for text in keyboard:
        surface = small_font.render(text, True, WHITE)
        screen.blit(surface, (panel_x + 10, y))
        y += section_space

def main():
    # Simulation area is smaller to accommodate UI panel
    panel_width = max(250, min(350, int(WIDTH * 0.2)))
    sim_width = WIDTH - panel_width
    sim_height = HEIGHT
    
    # Create resizable window
    screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
    pygame.display.set_caption("Ultimate Particle Physics Sandbox - Pressure-Temperature Control")
    clock = pygame.time.Clock()
    # Create fonts with size based on window height
    title_size = max(18, int(HEIGHT * 0.027))  # ~24 at 900px height
    font_size = max(15, int(HEIGHT * 0.024))   # ~22 at 900px height  
    small_size = max(13, int(HEIGHT * 0.019))  # ~17 at 900px height
    zone_size = max(12, int(HEIGHT * 0.018))   # ~16 at 900px height
    
    font = pygame.font.Font(None, font_size)
    small_font = pygame.font.Font(None, small_size)
    zone_font = pygame.font.Font(None, zone_size)
    
    system = ParticleSystem(sim_width, sim_height)
    running = True
    mouse_pressed = [False, False, False]
    
    while running:
        keys = pygame.key.get_mods()
        shift_held = keys & pygame.KMOD_SHIFT
        ctrl_held = keys & pygame.KMOD_CTRL
        alt_held = keys & pygame.KMOD_ALT
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # Handle window resize
            elif event.type == pygame.VIDEORESIZE:
                new_width, new_height = event.w, event.h
                screen = pygame.display.set_mode((new_width, new_height), pygame.RESIZABLE)
                # Update simulation dimensions
                panel_width = max(250, min(350, int(new_width * 0.2)))
                sim_width = new_width - panel_width
                sim_height = new_height
                system.sim_width = sim_width
                system.sim_height = sim_height
                # Recreate zones with new dimensions
                system.pressure_measurement_zones.clear()
                system.create_default_zones()
                # Recreate fonts with new size
                title_size = max(18, int(new_height * 0.027))
                font_size = max(15, int(new_height * 0.024))
                small_size = max(13, int(new_height * 0.019))
                zone_size = max(12, int(new_height * 0.018))
                font = pygame.font.Font(None, font_size)
                small_font = pygame.font.Font(None, small_size)
                zone_font = pygame.font.Font(None, zone_size)
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_c:
                    system.clear_particles()
                elif event.key == pygame.K_x:
                    system.clear_forces()
                elif event.key == pygame.K_SPACE:
                    system.paused = not system.paused
                elif event.key == pygame.K_g:
                    system.gravity = 0 if system.gravity != 0 else 0.1
                elif event.key == pygame.K_v:
                    system.show_vectors = not system.show_vectors
                elif event.key == pygame.K_f:
                    mx, my = pygame.mouse.get_pos()
                    if mx < sim_width:
                        system.spawn_explosion(mx, my, system.current_type)
                elif event.key == pygame.K_p:
                    mx, my = pygame.mouse.get_pos()
                    if mx < sim_width:
                        system.spawn_plasma(mx, my)
                
                elif event.key == pygame.K_LEFTBRACKET:
                    system.ambient_temperature = max(100, system.ambient_temperature - 100)
                elif event.key == pygame.K_RIGHTBRACKET:
                    system.ambient_temperature = min(2000, system.ambient_temperature + 100)
                
                elif event.key == pygame.K_1:
                    if system.target_pressure:
                        temp = system.adjust_temperature_for_pressure(0, system.target_pressure)
                        if temp:
                            print(f"Zone A: Set temperature to {temp:.1f}K for {system.target_pressure:.1f}Pa")
                
                elif event.key == pygame.K_2:
                    zone = system.pressure_measurement_zones[0]
                    pressure = system.adjust_pressure_for_temperature(0, zone.avg_temperature)
                    print(f"Zone A: At {zone.avg_temperature:.1f}K, pressure would be {pressure:.2f}Pa")
                
                elif event.key == pygame.K_3:
                    if system.target_pressure:
                        temp = system.adjust_temperature_for_pressure(1, system.target_pressure)
                        if temp:
                            print(f"Zone B: Set temperature to {temp:.1f}K for {system.target_pressure:.1f}Pa")
                
                elif event.key == pygame.K_4:
                    zone = system.pressure_measurement_zones[1]
                    pressure = system.adjust_pressure_for_temperature(1, zone.avg_temperature)
                    print(f"Zone B: At {zone.avg_temperature:.1f}K, pressure would be {pressure:.2f}Pa")
                
                elif event.key == pygame.K_5:
                    if system.target_pressure is None:
                        system.target_pressure = 100
                    else:
                        system.target_pressure += 100
                    print(f"Target pressure: {system.target_pressure:.1f}Pa")
                
                elif event.key == pygame.K_6:
                    if system.target_pressure is None:
                        system.target_pressure = 100
                    else:
                        system.target_pressure = max(0, system.target_pressure - 100)
                    print(f"Target pressure: {system.target_pressure:.1f}Pa")
                
                elif event.key == pygame.K_q:
                    system.current_type = ParticleType.ELECTRON
                elif event.key == pygame.K_w:
                    system.current_type = ParticleType.PROTON
                elif event.key == pygame.K_e:
                    system.current_type = ParticleType.NEUTRON
                elif event.key == pygame.K_r:
                    system.current_type = ParticleType.PHOTON
                elif event.key == pygame.K_t:
                    system.current_type = ParticleType.GAS
                elif event.key == pygame.K_y:
                    system.current_type = ParticleType.LIQUID
                elif event.key == pygame.K_u:
                    system.current_type = ParticleType.SOLID
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                
                # Only allow interactions in simulation area (not UI panel)
                if mx < sim_width:
                    if event.button == 1:
                        mouse_pressed[0] = True
                        if shift_held:
                            system.add_charge(mx, my, 1.0, 50)
                        elif ctrl_held:
                            system.add_charge(mx, my, -1.0, 50)
                        elif alt_held:
                            system.add_pressure_zone_force(mx, my, 100, 5)
                    elif event.button == 2:
                        mouse_pressed[1] = True
                        system.add_repeller(mx, my, 150)
                    elif event.button == 3:
                        mouse_pressed[2] = True
                        system.add_attractor(mx, my, 150)
            
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    mouse_pressed[0] = False
                elif event.button == 2:
                    mouse_pressed[1] = False
                elif event.button == 3:
                    mouse_pressed[2] = False
        
        # Continuous mouse input
        if mouse_pressed[0] and not (shift_held or ctrl_held or alt_held):
            mx, my = pygame.mouse.get_pos()
            if mx < sim_width:  # Only in simulation area
                for _ in range(3):
                    vx = random.uniform(-2, 2)
                    vy = random.uniform(-2, 2)
                    system.add_particle(mx, my, vx, vy)
        
        # Update
        system.update()
        
        # Get current screen size (in case of resize)
        current_width, current_height = screen.get_size()
        
        # Draw
        screen.fill(BLACK)
        system.draw(screen)
        
        # Draw pressure zones
        for zone in system.pressure_measurement_zones:
            zone.draw(screen, zone_font)
        
        # Draw UI panel with current screen dimensions
        draw_ui_panel(screen, system, font, small_font, current_width, current_height)
        
        pygame.display.flip()
        clock.tick(FPS)
    
    pygame.quit()

if __name__ == "__main__":
    main()
