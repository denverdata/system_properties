# Test Plan for Data Series Generation and CSV Output

## Overview
This document outlines the test plan for verifying the data series generation and CSV output functionality for the physics system models.

## Test Approach
The tests will verify that:
1. Parameter variations work correctly
2. High precision is maintained throughout calculations
3. CSV output is correctly formatted
4. Interval calculations are accurate

## Test Cases

### 1. Basic Single Parameter Variation

```python
# Test file: test_single_param_variation.py

import os
import csv
from uniform_sphere import UniformSphere

def test_radius_variation():
    """Test varying the radius parameter for a uniform sphere."""
    # Initialize sphere with fixed parameters
    sphere = UniformSphere(radius="6.37e6", mass="5.97e24")
    
    # Configure dataset to vary radius from 6.0e6 to 7.0e6 with 5 intervals
    sphere.configure_dataset(
        param_name="radius",
        start_value="6.0e6",
        end_value="7.0e6",
        other_props=["volume", "surface_gravity", "escape_velocity"]
    )
    
    # Generate the data series
    data = sphere.generate_series(intervals=5)
    
    # Verify data structure
    assert len(data) == 6  # 5 intervals means 6 data points (including start and end)
    
    # Verify parameter values are evenly distributed
    radii = [point["radius"] for point in data]
    expected_radii = ["6.0e6", "6.2e6", "6.4e6", "6.6e6", "6.8e6", "7.0e6"]
    for i, radius in enumerate(radii):
        assert float(radius) == float(expected_radii[i])
    
    # Verify other properties are calculated correctly
    for point in data:
        assert "volume" in point
        assert "surface_gravity" in point
        assert "escape_velocity" in point
    
    # Export to CSV
    csv_file = "test_radius_variation.csv"
    sphere.to_csv(csv_file)
    
    # Verify CSV file exists
    assert os.path.exists(csv_file)
    
    # Read and verify CSV content
    with open(csv_file, 'r') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        assert len(rows) == 6
        
        # Verify headers
        headers = reader.fieldnames
        assert "radius" in headers
        assert "volume" in headers
        assert "surface_gravity" in headers
        assert "escape_velocity" in headers
        
    # Clean up
    os.remove(csv_file)
```

### 2. Dual Parameter Variation

```python
# Test file: test_dual_param_variation.py

import os
import csv
from orbital_system import UniformOrbitalSystem

def test_mass_distance_variation():
    """Test varying two parameters for an orbital system."""
    # Initialize orbital system with fixed parameters
    orbital = UniformOrbitalSystem(
        m1="5.97e24",  # Earth mass (kg)
        m2="7.34e22",  # Moon mass (kg)
        r1="6.37e6",   # Earth radius (m)
        r2="1.74e6",   # Moon radius (m)
        r_o="3.84e8"   # Earth-Moon distance (m)
    )
    
    # Configure dual dataset
    orbital.configure_dual_dataset(
        param1="m1", start1="5.0e24", end1="6.0e24",
        param2="r_o", start2="3.0e8", end2="4.0e8",
        other_props=["total_mass", "reduced_mass", "orbital_period"]
    )
    
    # Generate data series
    data = orbital.generate_series_3d(intervals_x=3, intervals_y=3)
    
    # Verify data structure
    assert len(data) == 16  # 4x4 grid (including start and end points)
    
    # Verify parameter values are evenly distributed
    m1_values = sorted(set(point["m1"] for point in data))
    r_o_values = sorted(set(point["r_o"] for point in data))
    
    assert len(m1_values) == 4
    assert len(r_o_values) == 4
    
    # Verify first and last values match our start/end
    assert float(m1_values[0]) == float("5.0e24")
    assert float(m1_values[-1]) == float("6.0e24")
    assert float(r_o_values[0]) == float("3.0e8")
    assert float(r_o_values[-1]) == float("4.0e8")
    
    # Export to CSV
    csv_file = "test_dual_param.csv"
    orbital.to_csv(csv_file)
    
    # Verify CSV exists
    assert os.path.exists(csv_file)
    
    # Clean up
    os.remove(csv_file)
```

### 3. Precision Test

```python
# Test file: test_precision_series.py

from uniform_disc import UniformDisc
import decimal

def test_maintained_precision():
    """Test that precision is maintained throughout series generation."""
    # Initialize with high-precision values
    disc = UniformDisc(
        radius="3.1415926535897932384626433832795028841971693993751058209749445923",
        thickness="1.4142135623730950488016887242096980785696718753769480731766797379",
        mass="2.7182818284590452353602874713526624977572470936999595749669676277",
        rotational_frequency="1.6180339887498948482045868343656381177203091798057628621354486227"
    )
    
    # Configure dataset
    disc.configure_dataset(
        param_name="radius",
        start_value="3.0",
        end_value="4.0",
        other_props=["moment_of_inertia", "angular_momentum"]
    )
    
    # Generate data
    data = disc.generate_series(intervals=10)
    
    # Verify each data point maintains high precision in calculations
    for point in data:
        # Extract moment of inertia value
        moment = point["moment_of_inertia"]
        
        # Convert to Decimal for precision checking
        d_moment = decimal.Decimal(moment)
        
        # Verify it has sufficient precision
        # (string representation should have at least 8 significant digits)
        str_moment = str(d_moment)
        significant_digits = len(str_moment.replace('.', '').replace('e', '').replace('-', '').replace('+', ''))
        assert significant_digits >= 8
        
    # Export to CSV and verify formatting
    csv_file = "precision_test.csv"
    disc.to_csv(csv_file)
    
    # Verify CSV maintains precision
    import csv
    with open(csv_file, 'r') as f:
        reader = csv.DictReader(f)
        csv_data = list(reader)
        
        # Check scientific notation format with 8 digits
        for row in csv_data:
            for key, value in row.items():
                if key != "radius":  # radius is our independent variable
                    # Check scientific notation format
                    assert 'e' in value
                    
                    # Check precision
                    mantissa = value.split('e')[0]
                    decimal_part = mantissa.split('.')[1] if '.' in mantissa else ''
                    assert len(decimal_part) == 8
```

### 4. CSV Format Test

```python
# Test file: test_csv_format.py

import csv
import os
from uniform_sphere import UniformSphere

def test_csv_headers_and_format():
    """Test that CSV output has correct headers and format."""
    # Initialize sphere
    sphere = UniformSphere(radius="6.37e6", mass="5.97e24")
    
    # Configure simple dataset
    sphere.configure_dataset(
        param_name="mass",
        start_value="5.0e24",
        end_value="6.0e24",
        other_props=["volume", "density", "surface_gravity"]
    )
    
    # Generate small series
    sphere.generate_series(intervals=2)
    
    # Export to CSV
    csv_file = "format_test.csv"
    sphere.to_csv(csv_file)
    
    # Check file exists
    assert os.path.exists(csv_file)
    
    # Read CSV and check format
    with open(csv_file, 'r') as f:
        # Check header row
        first_line = f.readline().strip()
        headers = first_line.split(',')
        
        # Verify all expected headers are present
        assert "mass" in headers
        assert "volume" in headers
        assert "density" in headers
        assert "surface_gravity" in headers
        
        # Reset file pointer
        f.seek(0)
        
        # Read all rows
        reader = csv.reader(f)
        rows = list(reader)
        
        # Header row plus 3 data points (start, middle, end)
        assert len(rows) == 4
        
        # Check scientific notation format in cells
        for row in rows[1:]:  # Skip header
            for cell in row:
                # If it's a number, it should be in scientific notation
                if any(c.isdigit() for c in cell):
                    assert 'e' in cell
    
    # Clean up
    os.remove(csv_file)
```

### 5. Boundary Tests

```python
# Test file: test_boundaries.py

import pytest
from uniform_sphere import UniformSphere

def test_invalid_parameter():
    """Test handling of invalid parameter names."""
    sphere = UniformSphere(radius="6.37e6", mass="5.97e24")
    
    # Try to configure dataset with non-existent parameter
    with pytest.raises(ValueError):
        sphere.configure_dataset(
            param_name="nonexistent_param",
            start_value="1.0",
            end_value="2.0"
        )

def test_invalid_range():
    """Test handling of invalid parameter ranges."""
    sphere = UniformSphere(radius="6.37e6", mass="5.97e24")
    
    # Try to configure dataset with start > end
    with pytest.raises(ValueError):
        sphere.configure_dataset(
            param_name="radius",
            start_value="8.0e6",
            end_value="7.0e6"
        )

def test_zero_intervals():
    """Test handling of zero intervals."""
    sphere = UniformSphere(radius="6.37e6", mass="5.97e24")
    
    # Configure valid dataset
    sphere.configure_dataset(
        param_name="radius",
        start_value="6.0e6",
        end_value="7.0e6"
    )
    
    # Try to generate with zero intervals
    with pytest.raises(ValueError):
        sphere.generate_series(intervals=0)

def test_extreme_values():
    """Test with extreme parameter values."""
    # Very large values
    sphere = UniformSphere(radius="6.37e6", mass="5.97e24")
    sphere.configure_dataset(
        param_name="mass",
        start_value="1.0e30",  # Very large
        end_value="1.0e32",
        other_props=["surface_gravity"]
    )
    
    data = sphere.generate_series(intervals=3)
    
    # Verify data was generated correctly
    assert len(data) == 4
    assert float(data[0]["mass"]) == float("1.0e30")
    assert float(data[-1]["mass"]) == float("1.0e32")
    
    # Very small values
    sphere = UniformSphere(radius="6.37e6", mass="5.97e24")
    sphere.configure_dataset(
        param_name="rotational_frequency",
        start_value="1.0e-20",  # Very small
        end_value="1.0e-18",
        other_props=["angular_velocity"]
    )
    
    data = sphere.generate_series(intervals=3)
    
    # Verify data was generated correctly
    assert len(data) == 4
    assert float(data[0]["rotational_frequency"]) == float("1.0e-20")
    assert float(data[-1]["rotational_frequency"]) == float("1.0e-18")
```

## Integration Test Case

```python
# Test file: test_integration.py

import os
import csv
from uniform_sphere import UniformSphere
from uniform_disc import UniformDisc
from orbital_system import UniformOrbitalSystem

def test_complete_workflow():
    """Test the complete workflow for all system types."""
    # 1. Test UniformSphere
    sphere = UniformSphere(radius="6.37e6", mass="5.97e24")
    sphere.configure_dataset(
        param_name="radius",
        start_value="6.0e6",
        end_value="7.0e6",
        other_props=["volume", "surface_gravity"]
    )
    sphere_data = sphere.generate_series(intervals=5)
    sphere.to_csv("sphere_data.csv")
    
    # 2. Test UniformDisc
    disc = UniformDisc(
        radius="3.0e3",
        thickness="5.0e2",
        mass="1.5e13",
        rotational_frequency="2.0e-4"
    )
    disc.configure_dataset(
        param_name="rotational_frequency",
        start_value="1.0e-4",
        end_value="3.0e-4",
        other_props=["angular_velocity", "rotational_kinetic_energy"]
    )
    disc_data = disc.generate_series(intervals=5)
    disc.to_csv("disc_data.csv")
    
    # 3. Test UniformOrbitalSystem
    orbital = UniformOrbitalSystem(
        m1="5.97e24",
        m2="7.34e22",
        r1="6.37e6",
        r2="1.74e6",
        r_o="3.84e8"
    )
    orbital.configure_dual_dataset(
        param1="m1", start1="5.0e24", end1="6.0e24",
        param2="r_o", start2="3.0e8", end2="4.0e8",
        other_props=["orbital_period", "total_energy"]
    )
    orbital_data = orbital.generate_series_3d(intervals_x=3, intervals_y=3)
    orbital.to_csv("orbital_data.csv")
    
    # Verify all CSV files were created
    assert os.path.exists("sphere_data.csv")
    assert os.path.exists("disc_data.csv")
    assert os.path.exists("orbital_data.csv")
    
    # Clean up
    os.remove("sphere_data.csv")
    os.remove("disc_data.csv")
    os.remove("orbital_data.csv")
```

## Next Steps
After implementing the data series generation and CSV output functionality, these tests should be run to verify the implementation works correctly. The test results will help identify any issues that need to be fixed before the final release.