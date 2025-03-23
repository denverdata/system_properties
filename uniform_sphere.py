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
        
        # Surface gravity (g = G*m/r^2)
        self._properties['surface_gravity'] = constants.G * self.mass / (self.radius**2)
        
        # Escape velocity (v_esc = sqrt(2*G*m/r))
        self._properties['escape_velocity'] = (
            (Decimal('2') * constants.G * self.mass / self.radius).sqrt()
        )
        
        # Moment of inertia for a solid sphere (I = 2/5 * m * r^2)
        self._properties['moment_of_inertia'] = (
            Decimal('2') / Decimal('5') * self.mass * self.radius**2
        )
        
        # Gravitational potential energy at surface (U = -G*m^2/r)
        self._properties['gravitational_potential_energy'] = (
            -constants.G * self.mass * self.mass / self.radius
        )
        
        # Gravitational binding energy (Ω = 3/5 * G*m^2/r)
        self._properties['gravitational_binding_energy'] = (
            Decimal('3') / Decimal('5') * constants.G * self.mass * self.mass / self.radius
        )
        
        # If rotational frequency is provided, calculate rotational properties
        if self.rotational_frequency is not None:
            # Angular velocity (ω = 2π * frequency)
            angular_velocity = Decimal('2') * constants.PI * self.rotational_frequency
            self._properties['angular_velocity'] = angular_velocity
            
            # Rotational kinetic energy (E_rot = 1/2 * I * ω^2)
            self._properties['rotational_kinetic_energy'] = (
                Decimal('0.5') * self._properties['moment_of_inertia'] * angular_velocity**2
            )
            
            # Angular momentum (L = I * ω)
            self._properties['angular_momentum'] = (
                self._properties['moment_of_inertia'] * angular_velocity
            )
            
            # Centripetal acceleration at equator (a_c = ω^2 * r)
            self._properties['equatorial_centripetal_acceleration'] = (
                angular_velocity**2 * self.radius
            )
            
            # Effective gravity at equator (g_eff = g - a_c)
            self._properties['effective_equatorial_gravity'] = (
                self._properties['surface_gravity'] - self._properties['equatorial_centripetal_acceleration']
            )
            
            # Tangential velocity at equator (v_t = ω * r)
            self._properties['equatorial_tangential_velocity'] = (
                angular_velocity * self.radius
            )