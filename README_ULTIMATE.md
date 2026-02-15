# Ultimate Particle Physics Sandbox 🌡️💨
## Complete Pressure-Temperature Control & Ideal Gas Law Simulation

---

## 🆕 ULTIMATE FEATURES - PRESSURE-TEMPERATURE CONTROL

### **NEW: Pressure Measurement Zones**

The simulation now includes **dedicated pressure measurement zones** that calculate real-time pressure based on particle behavior using the **Ideal Gas Law**.

#### **Two Pressure Zones:**
- **Zone A (Left)**: Yellow rectangle showing real-time measurements
- **Zone B (Right)**: Independent pressure measurement zone

#### **What Each Zone Shows:**
1. **Particle Count**: Number of particles currently in the zone
2. **Temperature**: Average temperature of particles in the zone (Kelvin)
3. **Pressure**: Calculated pressure in Pascals (Pa)
4. **Volume**: Fixed zone volume (based on pixel area)

---

## 🔬 THE IDEAL GAS LAW

### **PV = nRT**

The simulation uses the **Ideal Gas Law** to calculate pressure:

```
P = Pressure (Pascal)
V = Volume (m³)
n = Number of moles (amount of gas)
R = Gas constant (8.314 J/(mol·K))
T = Temperature (Kelvin)
```

### **How It Works:**

**Pressure Calculation:**
```
P = (n × R × T) / V
```

**Temperature for Target Pressure:**
```
T = (P × V) / (n × R)
```

**Pressure for Given Temperature:**
```
P = (n × R × T) / V
```

---

## 🎮 PRESSURE-TEMPERATURE CONTROLS

### **Interactive Controls:**

| Key | Action | Description |
|-----|--------|-------------|
| **5** | Increase Target P | +100 Pa to target pressure |
| **6** | Decrease Target P | -100 Pa from target pressure |
| **1** | Zone A → Target P | Adjusts Zone A temp to reach target pressure |
| **2** | Zone A P at T | Shows pressure Zone A would have at current temp |
| **3** | Zone B → Target P | Adjusts Zone B temp to reach target pressure |
| **4** | Zone B P at T | Shows pressure Zone B would have at current temp |

### **How to Use:**

#### **Example 1: Set Specific Pressure in a Zone**
```
1. Press 5 multiple times to set target pressure (e.g., 800 Pa)
2. Spawn gas particles in Zone A
3. Press 1 to adjust Zone A temperature to achieve 800 Pa
4. Watch particles speed up/slow down as temperature adjusts!
```

#### **Example 2: Calculate Pressure at Temperature**
```
1. Spawn particles in Zone B
2. Press ] to increase ambient temperature
3. Press 4 to see what pressure Zone B has at current temperature
4. Console shows: "Zone B: At 500.0K, pressure would be 654.32Pa"
```

#### **Example 3: Compare Zones**
```
1. Set target pressure to 600 Pa (press 5 six times)
2. Spawn 50 particles in Zone A
3. Press 1 (adjust Zone A to target)
4. Spawn 50 particles in Zone B
5. Press 3 (adjust Zone B to target)
6. Compare: Same pressure, same particle count, same temperature!
```

---

## 📊 PRESSURE-TEMPERATURE RELATIONSHIP

### **Demonstrations:**

#### **1. Direct Relationship (Constant Volume & Particles)**
- **More Temperature → More Pressure**
- **Less Temperature → Less Pressure**

**Experiment:**
```
1. Spawn 100 gas particles in Zone A
2. Note the pressure (e.g., 450 Pa at 300K)
3. Press ] multiple times to increase temperature to 600K
4. Observe: Pressure doubles! (~900 Pa)
5. Press [ to decrease temperature to 150K
6. Observe: Pressure halves! (~225 Pa)
```

**Why?** Higher temperature = faster particles = more collisions = higher pressure

#### **2. Particle Count Effect (Constant Temperature & Volume)**
- **More Particles → More Pressure**
- **Fewer Particles → Less Pressure**

**Experiment:**
```
1. Clear all particles (C key)
2. Spawn 10 particles in Zone A
3. Note pressure (e.g., 45 Pa)
4. Spawn 90 more particles in same zone
5. Observe: Pressure increases ~10x! (~450 Pa)
```

**Why?** More particles = more collisions with walls = higher pressure

#### **3. Temperature Control for Target Pressure**
**Scenario:** You want exactly 700 Pa in Zone A

**Method:**
```
1. Press 5 seven times (Target P = 700 Pa)
2. Spawn particles in Zone A
3. Press 1 (adjusts temperature automatically)
4. Watch Zone A display show ~700 Pa!
```

**What Happened?**
The simulation calculated required temperature using:
```
T = (P × V) / (n × R)
T = (700 × volume) / (particle_count × 8.314)
```

---

## 🧪 SCIENTIFIC EXPERIMENTS

### **Experiment 1: Gay-Lussac's Law** (P ∝ T at constant V and n)
```
Setup:
- Spawn 50 gas particles in Zone A
- Note initial pressure and temperature

Steps:
1. Record: P₁ and T₁
2. Press ] five times to increase temp by 500K
3. Record: P₂ and T₂
4. Calculate: P₁/T₁ should equal P₂/T₂

Expected: If T doubles, P doubles
```

### **Experiment 2: Pressure Equilibrium**
```
Goal: Make both zones have equal pressure

Setup:
1. Spawn 30 particles in Zone A
2. Spawn 60 particles in Zone B
3. Note: Zone B has higher pressure

Steps:
1. Set target pressure = Zone A's current pressure
2. Press 3 to adjust Zone B temperature
3. Result: Zone B cools down (particles slow)
4. Now both zones have same pressure!

Observation: Fewer particles need higher temp
             More particles need lower temp
             for same pressure
```

### **Experiment 3: Ideal Gas Behavior**
```
Demonstrate: PV = nRT

Setup:
1. Clear all (C)
2. Set target pressure: 500 Pa
3. Spawn 40 gas particles in Zone A
4. Press 1 (adjust to target)
5. Note temperature T₁

Now test:
1. Clear all (C)
2. Keep target: 500 Pa
3. Spawn 80 gas particles in Zone A (2x more)
4. Press 1 (adjust to target)
5. Note temperature T₂

Result: T₂ ≈ T₁/2 (half temperature needed)
Why: 2x particles need 1/2 temperature for same pressure
```

### **Experiment 4: Temperature-Color-Pressure**
```
Visual demonstration with gas particles:

1. Spawn 100 GAS particles in Zone A
2. Current temp ~300K (particles cyan/blue)
3. Pressure shows ~450 Pa
4. Press ] many times (increase to 1000K)
5. Observe:
   - Particles turn RED (hot)
   - Particles move FASTER
   - Pressure INCREASES to ~1500 Pa
6. Press [ many times (decrease to 200K)
7. Observe:
   - Particles turn BLUE (cold)
   - Particles move SLOWER
   - Pressure DECREASES to ~300 Pa
```

---

## 📈 UNDERSTANDING THE DISPLAYS

### **Zone Information Box (Above Each Zone):**

```
┌─────────────────────────┐
│ Zone A                  │  ← Zone name
│ Particles: 45           │  ← Count in zone
│ Temperature: 487.3K     │  ← Average temp
│ Pressure: 654.87 Pa     │  ← Calculated P
└─────────────────────────┘
```

### **Main UI (Top Left):**

```
Avg Pressure: 542.43 Pa  ← Average of all zones
Target P: 600.0 Pa       ← Your set target (keys 5/6)
```

---

## 🎯 PRACTICAL APPLICATIONS

### **1. Chemistry Education**
- Visualize gas laws
- Understand pressure-temperature relationship
- See molecular motion and kinetic theory

### **2. Physics Demonstrations**
- Ideal gas law (PV=nRT)
- Kinetic molecular theory
- Thermal equilibrium

### **3. Engineering Concepts**
- Pressure vessel behavior
- Temperature control systems
- Gas compression/expansion

---

## 🔍 TECHNICAL DETAILS

### **Pressure Calculation Method**

The simulation uses a simplified ideal gas law:

```python
# Convert particle count to moles (simplified)
n = particle_count / 100

# Calculate volume from zone dimensions
volume = (width × height) / 10000  # Pixels² to m²

# Ideal Gas Law
pressure = (n × R × temperature) / volume
```

### **Why This Works:**

1. **Particle Count** represents amount of gas (n)
2. **Average Temperature** represents thermal energy (T)
3. **Zone Volume** is fixed (V)
4. **Gas Constant** is standard (R = 8.314)

### **Temperature Adjustment:**

When you press 1 or 3 to reach target pressure:

```python
required_temp = (target_pressure × volume) / (n × R)

# Then for each particle in zone:
particle.temperature = required_temp
```

This directly adjusts particle thermal energy!

---

## 💡 TIPS FOR BEST RESULTS

### **Getting Accurate Readings:**

1. **Spawn Enough Particles**: At least 20-30 for stable readings
2. **Let It Stabilize**: Wait 2-3 seconds after spawning
3. **Use Gas Particles**: Best for pressure demonstrations (press T)
4. **Turn Off Gravity**: Press G to disable gravity for pure pressure effects
5. **Clear Old Particles**: Press C before new experiments

### **For Temperature Experiments:**

1. Use **Gas particles** (they show temperature with color)
2. Keep particles **inside zones** for accurate readings
3. Use **[ ]** keys for manual temp control
4. Use **1/3** keys for automatic temp adjustment

### **For Pressure Experiments:**

1. Set **target pressure** first (keys 5/6)
2. **Spawn particles** in zone
3. Press **1 or 3** to auto-adjust
4. **Compare zones** with different conditions

---

## 🎓 LEARNING OBJECTIVES

After using this simulator, you should understand:

✅ **Ideal Gas Law**: PV = nRT and its applications  
✅ **Pressure-Temperature**: Direct proportional relationship  
✅ **Particle Count Effect**: More particles = more pressure  
✅ **Temperature Control**: How to achieve target pressure  
✅ **Kinetic Theory**: Temperature is particle motion  
✅ **Gas Behavior**: Real-time molecular dynamics  

---

## 🚀 COMPLETE CONTROL REFERENCE

### **Particle Types (Q/W/E/R/T/Y/U)**
- Q: Electron | W: Proton | E: Neutron | R: Photon
- T: **Gas** (best for pressure) | Y: Liquid | U: Solid

### **Mouse**
- LEFT: Spawn | RIGHT: Attractor | MIDDLE: Repeller
- SHIFT+LEFT: +Charge | CTRL+LEFT: -Charge | ALT+LEFT: Force Zone

### **Temperature**
- [ : Decrease ambient temp -100K
- ] : Increase ambient temp +100K

### **Pressure-Temperature**
- 5: Target P +100 Pa
- 6: Target P -100 Pa
- 1: Zone A → Target P (auto-adjust temp)
- 2: Show Zone A pressure at current temp
- 3: Zone B → Target P (auto-adjust temp)
- 4: Show Zone B pressure at current temp

### **Effects**
- F: Explosion | P: Plasma | G: Toggle Gravity
- V: Velocity Vectors | C: Clear Particles | X: Clear Forces
- SPACE: Pause | ESC: Quit

---

## 📝 EXAMPLE SESSION

**Goal: Demonstrate pressure doubles when temperature doubles**

```
1. Clear all (C key)
2. Set gravity off (G key) for pure pressure effect
3. Select Gas particles (T key)
4. Spawn 50 particles in Zone A (left click inside zone)
5. Wait 2 seconds for stabilization
6. Note readings:
   - Temperature: ~300K
   - Pressure: ~450 Pa
7. Set target pressure = 900 Pa (press 5 nine times)
8. Press 1 to adjust Zone A to target
9. Observe:
   - Temperature changed to ~600K (doubled!)
   - Pressure now ~900 Pa (doubled!)
   - Particles turned RED (hotter)
   - Moving much FASTER
10. Conclusion: P ∝ T confirmed! ✓
```

---

## 🎉 ADVANCED FEATURES SUMMARY

| Feature | Description | Control |
|---------|-------------|---------|
| **Pressure Zones** | 2 independent measurement zones | Always visible |
| **Real-time Pressure** | PV=nRT calculation | Automatic |
| **Temperature Control** | Adjust temp for target pressure | Keys 1,3 |
| **Pressure Prediction** | Calculate P at given T | Keys 2,4 |
| **Target Pressure** | Set desired pressure value | Keys 5,6 |
| **Color Feedback** | Gas particles show temperature | Automatic |
| **Zone Statistics** | Particle count, temp, pressure | Per zone |
| **Ideal Gas Law** | Full PV=nRT implementation | Automatic |

---

## 🏆 WHY THIS IS THE ULTIMATE VERSION

✨ **All Previous Features** + **Pressure-Temperature Control**  
✨ **Ideal Gas Law** Implementation  
✨ **Interactive Pressure Zones** with Real-time Calculations  
✨ **Bidirectional Control**: Set pressure → get temp, or vice versa  
✨ **Visual Feedback**: Color changes, velocity vectors  
✨ **Educational**: Perfect for chemistry/physics classes  
✨ **Accurate**: Real physics equations (PV=nRT)  
✨ **Interactive**: Experiment with pressure-temperature relationship  

---

**Version**: 3.0 Ultimate  
**Date**: February 11, 2026  
**Status**: Complete Pressure-Temperature Control System
