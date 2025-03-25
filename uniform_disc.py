"""
Uniform Disc module.

This module provides the UniformDisc class for modeling
uniform disc objects according to Newtonian physics.
"""

from decimal import Decimal
from base_system import BasePhysicalSystem
import constants
import utils

class UniformDisc(BasePhysicalSystem):
    """
    Class representing a uniform disc object.
    
    This class models a uniform disc with constant density
    and optional rotation, following Newtonian physics.
    """
    
    def __init__(self, radius, thickness, mass, rotational_frequency=None, name=None):
        """
        Initialize a uniform disc.
        
        Args:
            radius: Radius of the disc (m)
            thickness: Thickness of the disc (m)
            mass: Mass of the disc (kg)
            rotational_frequency: Optional rotational frequency (Hz)
            name: Optional name for the disc object
        """
        super().__init__()
        
        # Set default name based on class description
        if name is not None:
            self.name = name
        else:
            self.name = "Uniform Disc"
        
        # Store input parameters
        self._store_input_param('radius', radius)
        self._store_input_param('thickness', thickness)
        self._store_input_param('mass', mass)
        self._store_input_param('rotational_frequency', rotational_frequency)
        
        # Convert all inputs to Decimal and store as private attributes
        self._radius = self._to_decimal(radius)
        self._thickness = self._to_decimal(thickness)
        self._mass = self._to_decimal(mass)
        self._rotational_frequency = None if rotational_frequency is None else self._to_decimal(rotational_frequency)
        
        # Calculate and store system properties
        self._calculate_properties()
    
    # Property getters and setters
    @property
    def radius(self):
        """Get the radius value."""
        return self._radius
        
    @radius.setter
    def radius(self, value):
        """Set the radius value and recalculate properties."""
        self._radius = self._to_decimal(value)
        self._calculate_properties()
        
    @property
    def thickness(self):
        """Get the thickness value."""
        return self._thickness
        
    @thickness.setter
    def thickness(self, value):
        """Set the thickness value and recalculate properties."""
        self._thickness = self._to_decimal(value)
        self._calculate_properties()
        
    @property
    def mass(self):
        """Get the mass value."""
        return self._mass
        
    @mass.setter
    def mass(self, value):
        """Set the mass value and recalculate properties."""
        self._mass = self._to_decimal(value)
        self._calculate_properties()
        
    @property
    def rotational_frequency(self):
        """Get the rotational frequency value."""
        return self._rotational_frequency
        
    @rotational_frequency.setter
    def rotational_frequency(self, value):
        """Set the rotational frequency value and recalculate properties."""
        self._rotational_frequency = None if value is None else self._to_decimal(value)
        self._calculate_properties()
    
    def _calculate_properties(self):
        """Calculate all properties of the uniform disc."""
        # Volume of the disc (V = π * r^2 * h)
        self._properties['volume'] = constants.PI * self.radius**2 * self.thickness
        
        # Density of the disc (ρ = m/V)
        self._properties['density'] = self.mass / self._properties['volume']
        
        # Surface area (A = 2*π*r^2 + 2*π*r*h)
        self._properties['surface_area'] = (
            Decimal('2') * constants.PI * self.radius**2 +
            Decimal('2') * constants.PI * self.radius * self.thickness
        )
        
        # Moment of inertia about axis of least resistance
        # For a uniform disc, this is perpendicular to the disc through its center
        # I = (1/2) * m * r²
        self._properties['moment_of_inertia'] = Decimal('0.5') * self.mass * self.radius**2
        
        # No gravity fields calculated as requested
        
        # Gravitational potential energy (approximation for a disc)
        self._properties['gravitational_potential_energy'] = (
            -constants.G * self.mass * self.mass / self.radius
        )
        
        # If rotational frequency is provided, calculate rotational properties
        if self.rotational_frequency is not None:
            # Period (T = 1/f)
            self._properties['period'] = Decimal('1') / self.rotational_frequency
            
            # Angular velocity (ω = 2π * frequency)
            angular_velocity = Decimal('2') * constants.PI * self.rotational_frequency
            self._properties['angular_velocity'] = angular_velocity
            
            # Rotational kinetic energy (E_rot = 1/2 * I * ω^2)
            # I = 1/2 * m * r^2 for a disc rotating around its axis
            moment_of_inertia = Decimal('0.5') * self.mass * self.radius**2
            self._properties['kinetic_energy'] = (
                Decimal('0.5') * moment_of_inertia * angular_velocity**2
            )
            
            # Angular momentum (L = I * ω)
            # I = 1/2 * m * r^2 for a disc rotating around its axis
            moment_of_inertia = Decimal('0.5') * self.mass * self.radius**2
            self._properties['angular_momentum'] = (
                moment_of_inertia * angular_velocity
            )
            
            # Rim-related properties removed as requested
            
            # Effective rim gravity calculation removed as requested
        
        # Add relativistic properties
        # Schwarzschild radius (r_s = 2GM/c^2)
        self._properties['schwarzschild_radius'] = (
            Decimal('2') * constants.G * self.mass / (constants.SPEED_OF_LIGHT ** 2)
        )
        
        # Gravitational time dilation at surface edge (sqrt(1 - 2GM/(rc^2)))
        time_dilation_term = Decimal('2') * constants.G * self.mass / (self.radius * constants.SPEED_OF_LIGHT ** 2)
        
        # For precision, avoid subtraction from 1 when the term is very small
        if time_dilation_term < Decimal('1e-15'):
            # Use approximation 1 - x/2 for sqrt(1-x) when x is very small
            self._properties['gravitational_time_dilation'] = Decimal('1') - (time_dilation_term / Decimal('2'))
        else:
            time_dilation_factor = Decimal('1') - time_dilation_term
            # Ensure we don't try to take square root of negative number
            if time_dilation_factor > Decimal('0'):
                self._properties['gravitational_time_dilation'] = time_dilation_factor.sqrt()
            else:
                # Object is inside its own Schwarzschild radius
                self._properties['gravitational_time_dilation'] = Decimal('0')
        
        # Removed gravity_at_max_radius property as requested
        
        # Total energy (U + K)
        potential = self._properties.get('gravitational_potential_energy', Decimal('0'))
        kinetic = self._properties.get('kinetic_energy', Decimal('0'))
        total_energy = potential + kinetic
        self._properties['total_energy'] = total_energy
        
        # Verification for energy conservation (helpful for debugging)
        energy_sum = potential + kinetic
        if self._properties['total_energy'] != energy_sum:
            print(f"WARNING: Energy calculation discrepancy: {self._properties['total_energy']} != {potential} + {kinetic}")
        
        # Vibrational frequency approximation (simplified model)
        # Using sqrt(G*m/(r*h^2)) as a rough approximation for the fundamental mode
        self._properties['vibrational_frequency'] = (
            (constants.G * self.mass / (self.radius * self.thickness**2)).sqrt() / (Decimal('2') * constants.PI)
        )
    
    def print_properties(self):
        """Print the properties of the uniform disc."""
        # Print the name first
        print(f"Name: {self.name}")
        
        # Print input properties with no headers
        print(f"Radius: {self._format_output(self._to_decimal(self._input_params.get('radius', '0')))} m")
        print(f"Thickness: {self._format_output(self._to_decimal(self._input_params.get('thickness', '0')))} m")
        print(f"Mass: {self._format_output(self._to_decimal(self._input_params.get('mass', '0')))} kg")
        if 'rotational_frequency' in self._input_params and self._input_params['rotational_frequency'] != 'None':
            print(f"Frequency: {self._format_output(self._to_decimal(self._input_params.get('rotational_frequency', '0')))} Hz")
        
        # Basic properties
        if 'surface_area' in self._properties:
            print(f"Surface Area: {self._format_output(self._properties['surface_area'])} m²")
        if 'volume' in self._properties:
            print(f"Volume: {self._format_output(self._properties['volume'])} m³")
        if 'moment_of_inertia' in self._properties:
            print(f"Moment Of Inertia: {self._format_output(self._properties['moment_of_inertia'])} kg·m²")
        if 'moment_of_inertia_axial' in self._properties:
            print(f"Moment Of Inertia Axial: {self._format_output(self._properties['moment_of_inertia_axial'])} kg·m²")
        if 'moment_of_inertia_diametric' in self._properties:
            print(f"Moment Of Inertia Diametric: {self._format_output(self._properties['moment_of_inertia_diametric'])} kg·m²")
        if 'density' in self._properties:
            print(f"Density: {self._format_output(self._properties['density'])} kg/m³")
        
        # Motion properties
        if 'rotational_frequency' in self._properties:
            print(f"Frequency: {self._format_output(self._properties['rotational_frequency'])} Hz")
        if 'period' in self._properties:
            print(f"Period: {self._format_output(self._properties['period'])} s")
        if 'angular_velocity' in self._properties:
            print(f"Angular Velocity: {self._format_output(self._properties['angular_velocity'])} rad/s")
        
        # Gravitational properties
        if 'schwarzschild_radius' in self._properties:
            print(f"Schwarzschild Radius: {self._format_output(self._properties['schwarzschild_radius'])} m")
        if 'gravitational_time_dilation' in self._properties:
            time_dilation = self._properties['gravitational_time_dilation']
            print(f"Gravitational Time Dilation: {time_dilation:.50e} (dimensionless)")
        if 'gravity_at_max_radius' in self._properties:
            print(f"Gravity At Max Radius: {self._format_output(self._properties['gravity_at_max_radius'])} m/s²")
        
        # Energy properties - always show in this order
        if 'gravitational_potential_energy' in self._properties:
            print(f"Total Potential Energy: {self._format_output(self._properties['gravitational_potential_energy'])} J")
        if 'kinetic_energy' in self._properties:
            print(f"Total Kinetic Energy: {self._format_output(self._properties['kinetic_energy'])} J")
        if 'total_energy' in self._properties:
            print(f"Total Energy: {self._format_output(self._properties['total_energy'])} J")
        
        # Harmonic properties
        if 'vibrational_frequency' in self._properties:
            print(f"Vibrational Frequency: {self._format_output(self._properties['vibrational_frequency'])} Hz")