# Uniform Disc Vibrational Frequency Formula Update

## Current Implementation
The UniformDisc class currently uses a rough approximation for calculating the vibrational frequency:

```python
# Vibrational frequency approximation (simplified model)
# Using sqrt(G*m/(r*h^2)) as a rough approximation for the fundamental mode
self._properties['vibrational_frequency'] = (
    (constants.G * self.mass / (self.radius * self.thickness**2)).sqrt() / (Decimal('2') * constants.PI)
)
```

## Required Change
Replace the rough approximation with the full formula for calculating the fundamental mode of a uniform disc.

The exact implementation should:

1. Use the proper physics formula for a vibrating disc's fundamental frequency
2. Maintain all existing Decimal precision requirements
3. Update the comments to reflect the more accurate formula being used

This change should maintain the same interface and output format, only improving the calculation method.