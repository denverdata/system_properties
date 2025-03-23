"""
Uniform Sphere module.

This module provides the UniformSphere class for modeling
uniform spherical objects according to Newtonian physics.
"""

from decimal import Decimal
from base_system import BasePhysicalSystem
import constants
import utils

class UniformSphere(BasePhysicalSystem):
    """
    Class representing a uniform spherical object.
    
    This class models a uniform sphere with constant density
    and optional rotation, following Newtonian physics.
    """
    
    def __init__(self, radius, mass, rotational_frequency=None):
        """
        Initialize a uniform sphere.
        
        Args:
            radius: Radius of the sphere (m)
            mass: Mass of the sphere (kg)
            rotational_frequency: Optional rotational frequency (Hz)
        """
        super().__init__()
        
        # Store input parameters
        self._store_input_param('radius', radius)
        self._store_input_param('mass', mass)
        self._store_input_param('rotational_frequency', rotational_frequency)
        
        # Convert all inputs to Decimal and store as private attributes
        self._radius = self._to_decimal(radius)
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
        """Calculate all properties of the uniform sphere."""
        # Volume of the sphere (V = 4/3 * π * r^3)
        self._properties['volume'] = (
            Decimal('4') / Decimal('3') * constants.PI * self.radius**3
        )
        
        # Density of the sphere (ρ = m/V)
        self._properties['density'] = self.mass / self._properties['volume']
        
        # Surface area of the sphere (A = 4 * π * r^2)
        self._properties['surface_area'] = Decimal('4') * constants.PI * self.radius**2
        
        # Escape velocity (v_esc = sqrt(2*G*m/r))
        self._properties['escape_velocity'] = (
            (Decimal('2') * constants.G * self.mass / self.radius).sqrt()
        )
        
        # Gravitational potential energy at surface (U = -G*m^2/r)
        self._properties['gravitational_potential_energy'] = (
            -constants.G * self.mass * self.mass / self.radius
        )
        
        # Gravitational binding energy (Ω = 3/5 * G*m^2/r)
        self._properties['gravitational_binding_energy'] = (
            Decimal('3') / Decimal('5') * constants.G * self.mass * self.mass / self.radius
        )
        
        # Calculate period if rotational frequency is provided
        if self.rotational_frequency is not None:
            # Period (T = 1/f)
            self._properties['period'] = Decimal('1') / self.rotational_frequency
            
            # Angular velocity (ω = 2π * frequency)
            angular_velocity = Decimal('2') * constants.PI * self.rotational_frequency
            self._properties['angular_velocity'] = angular_velocity
            
            # Rotational kinetic energy (E_rot = 1/2 * I * ω^2)
            # I = 2/5 * m * r^2 for a solid sphere
            moment_of_inertia = Decimal('2') / Decimal('5') * self.mass * self.radius**2
            self._properties['kinetic_energy'] = (
                Decimal('0.5') * moment_of_inertia * angular_velocity**2
            )
            
            # Angular momentum (L = I * ω)
            # I = 2/5 * m * r^2 for a solid sphere
            moment_of_inertia = Decimal('2') / Decimal('5') * self.mass * self.radius**2
            self._properties['angular_momentum'] = (
                moment_of_inertia * angular_velocity
            )
            
            # Equatorial properties removed as requested
        
        # Add relativistic properties
        # Schwarzschild radius (r_s = 2GM/c^2)
        self._properties['schwarzschild_radius'] = (
            Decimal('2') * constants.G * self.mass / (constants.SPEED_OF_LIGHT ** 2)
        )
        
        # Gravitational time dilation at surface (sqrt(1 - 2GM/(rc^2)))
        time_dilation_factor = Decimal('1') - (
            Decimal('2') * constants.G * self.mass / (self.radius * constants.SPEED_OF_LIGHT ** 2)
        )
        # Ensure we don't try to take square root of negative number
        if time_dilation_factor > Decimal('0'):
            self._properties['gravitational_time_dilation'] = time_dilation_factor.sqrt()
        else:
            self._properties['gravitational_time_dilation'] = Decimal('0')
        
        # Removed gravity_at_max_radius property as requested
        
        # Total energy (U + K)
        total_energy = self._properties['gravitational_potential_energy']
        if 'kinetic_energy' in self._properties:
            total_energy += self._properties['kinetic_energy']
        self._properties['total_energy'] = total_energy
        
        # Vibrational frequency approximation (simplified model)
        # Using sqrt(G*m/r^3) as approximation for fundamental mode
        self._properties['vibrational_frequency'] = (
            (constants.G * self.mass / (self.radius ** 3)).sqrt() / (Decimal('2') * constants.PI)
        )
    
    def print_properties(self):
        """Print the properties of the uniform sphere."""
        # Print a simple header
        print(f"Properties for {self.__class__.__name__}:")
        print("=" * 40)
        
        # Print input parameters in specific order
        print(f"Radius: {self._input_params.get('radius', 'N/A')}")
        print(f"Mass: {self._input_params.get('mass', 'N/A')}")
        if 'rotational_frequency' in self._input_params:
            print(f"Rotational Frequency: {self._input_params.get('rotational_frequency', 'N/A')}")
        
        # Print calculated properties in specific order
        property_order = [
            'volume', 'density', 'surface_area', 'escape_velocity',
            'gravitational_potential_energy', 'gravitational_binding_energy',
            'period', 'angular_velocity', 'kinetic_energy', 'angular_momentum',
            'schwarzschild_radius', 'gravitational_time_dilation',
            'total_energy', 'vibrational_frequency'
        ]
        
        for prop in property_order:
            if prop in self._properties:
                formatted_key = prop.replace('_', ' ').title()
                formatted_value = self._format_output(self._properties[prop])
                print(f"{formatted_key}: {formatted_value}")
        
        print("=" * 40)