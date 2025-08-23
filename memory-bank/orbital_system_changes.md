# Changes to orbital_system.py

## Add 'orbital_frequency' to `_calculate_properties` Method

Insert the following line after line 204:

```python
self._properties['orbital_frequency'] = self._properties['rotational_frequency']
```

## Update `print_properties` Method

Insert the following line after line 361:

```python
print(f"Orbital Frequency: {self._format_output(self._properties['orbital_frequency'])} Hz")
```

## Documentation Update

Add the following comment before line 205 in `_calculate_properties` method:

```python
# 'orbital_frequency' is added for clarity, mirroring 'rotational_frequency' which represents the orbital frequency