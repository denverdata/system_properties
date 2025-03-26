# Orbital System Rotational Frequency Plan

## Overview
This plan outlines the steps to add two new optional properties to the UniformOrbitalSystem class: rfreq1 and rfreq2, representing the rotational frequencies of the central and orbiting bodies respectively. These properties will default to 0 when not specified.

## Implementation Plan

### 1. Modify the UniformOrbitalSystem class initialization
- Update the `__init__` method signature to accept the new optional parameters `rfreq1` and `rfreq2`
- Set default values of 0 for both parameters
- Update the docstring to document the new parameters
- Store the input parameters using the existing `_store_input_param` method
- Add conversion to Decimal and private attribute storage

### 2. Add property getters and setters
- Implement property getters and setters for both new properties
- Follow the same pattern as existing properties
- Ensure the setters recalculate system properties when changed

### 3. Update the print_properties method
- Add display of the new properties in the output
- Ensure consistent formatting with other properties

### 4. Fix the bug identified in activeContext.md
- Remove the reference to the non-existent property 'gravity_at_max_radius' in line 286
- This will prevent errors when printing properties

### 5. Update orbital_properties.py to handle the new parameters
- Modify parameter parsing to accept rfreq1 and rfreq2
- Pass these values to the UniformOrbitalSystem constructor

### 6. Test using orbital_properties.py
- Test with various parameter combinations
- Verify the properties are properly stored and displayed

## Implementation Flow

```mermaid
flowchart TD
    A[Start] --> B[Modify UniformOrbitalSystem __init__]
    B --> C[Add property getters/setters]
    C --> D[Update print_properties method]
    D --> E[Fix gravity_at_max_radius bug]
    E --> F[Update orbital_properties.py]
    F --> G[Test implementation]
    G --> H[Complete]
```

## Code Changes

### 1. Class Initialization Update
```python
def __init__(self, m1, m2, r1, r2, r_o, rfreq1=0, rfreq2=0, name=None):
    """
    Initialize a uniform orbital system.
    
    Args:
        m1: Mass of first body (kg)
        m2: Mass of second body (kg)
        r1: Radius of first body (m)
        r2: Radius of second body (m)
        r_o: Orbital radius - distance between centers of mass (m)
        rfreq1: Optional rotational frequency of first body (Hz), defaults to 0
        rfreq2: Optional rotational frequency of second body (Hz), defaults to 0
        name: Optional name for the orbital system
    """
    super().__init__()
    
    # [existing code]
    
    # Store input parameters for new properties
    self._store_input_param('rfreq1', rfreq1)
    self._store_input_param('rfreq2', rfreq2)
    
    # Convert and store as private attributes
    self._rfreq1 = self._to_decimal(rfreq1)
    self._rfreq2 = self._to_decimal(rfreq2)
    
    # [continue with existing code]
```

### 2. Property Getters and Setters
```python
@property
def rfreq1(self):
    """Get the rotational frequency of first body."""
    return self._rfreq1
    
@rfreq1.setter
def rfreq1(self, value):
    """Set the rotational frequency of first body and recalculate properties."""
    self._rfreq1 = self._to_decimal(value)
    self._calculate_properties()
    
@property
def rfreq2(self):
    """Get the rotational frequency of second body."""
    return self._rfreq2
    
@rfreq2.setter
def rfreq2(self, value):
    """Set the rotational frequency of second body and recalculate properties."""
    self._rfreq2 = self._to_decimal(value)
    self._calculate_properties()
```

### 3. Print Properties Update
```python
def print_properties(self):
    # [existing code]
    
    # Add display of rotational frequencies
    print(f"Body 1 Rotational Frequency: {self._format_output(self._rfreq1)} Hz")
    print(f"Body 2 Rotational Frequency: {self._format_output(self._rfreq2)} Hz")
    
    # [continue with existing code]
```

### 4. Bug Fix
Remove the line:
```python
print(f"Gravity At Max Radius: {self._format_output(self._properties['gravity_at_max_radius'])} m/s²")
```

### 5. orbital_properties.py Update
Ensure orbital_properties.py handles the new parameters by passing them to the constructor:
```python
# Create the orbital system
orbital_system = UniformOrbitalSystem(
    m1=params['mass1'],
    m2=params['mass2'],
    r1=params['radius1'],
    r2=params['radius2'],
    r_o=params['radius_o'],
    rfreq1=params.get('rfreq1', 0),  # Default to 0 if not provided
    rfreq2=params.get('rfreq2', 0),  # Default to 0 if not provided
    name="Orbital System from CLI parameters"
)
```

## Testing

Test commands:
```
python orbital_properties.py mass1=1000 mass2=100 radius1=10 radius2=5 radius_o=100
python orbital_properties.py mass1=1000 mass2=100 radius1=10 radius2=5 radius_o=100 rfreq1=0.5
python orbital_properties.py mass1=1000 mass2=100 radius1=10 radius2=5 radius_o=100 rfreq2=0.25
python orbital_properties.py mass1=1000 mass2=100 radius1=10 radius2=5 radius_o=100 rfreq1=0.5 rfreq2=0.25