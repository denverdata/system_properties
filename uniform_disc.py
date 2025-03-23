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
    
    def __init__(self, radius, thickness, mass, rotational_frequency=None):
        """
        Initialize a uniform disc.
        
        Args:
            radius: Radius of the disc (m)
            thickness: Thickness of the disc (m)
            mass: Mass of the disc (kg)
            rotational_frequency: Optional rotational frequency (Hz)
        """
        super().__init__()
        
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
        
        # Moment of inertia for a uniform disc around its axis (I = 1/2 * m * r^2)
        self._properties['moment_of_inertia'] = (
            Decimal('0.5') * self.mass * self.radius**2
        )
        # For compatibility
        self._properties['moment_of_inertia_axial'] = self._properties['moment_of_inertia']
        
        # Moment of inertia for a uniform disc around diameter (I = 1/4 * m * r^2 + 1/12 * m * h^2)
        self._properties['moment_of_inertia_diametric'] = (
            Decimal('0.25') * self.mass * self.radius**2 +
            self.mass * self.thickness**2 / Decimal('12')
        )
        
        # Gravitational field at center of faces (approximation for thin disc)
        # g = 2*G*m/(π*r^2) for thin disc at center
        self._properties['gravity_at_face_center'] = (
            Decimal('2') * constants.G * self.mass / (constants.PI * self.radius**2)
        )
        
        # Gravitational field at edge (approximation)
        # This is a simplified approximation, real value would require integration
        self._properties['gravity_at_edge'] = (
            constants.G * self.mass / (self.radius * self.thickness)
        )
        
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
            self._properties['kinetic_energy'] = (
                Decimal('0.5') * self._properties['moment_of_inertia'] * angular_velocity**2
            )
            
            # Angular momentum (L = I * ω)
            self._properties['angular_momentum'] = (
                self._properties['moment_of_inertia'] * angular_velocity
            )
            
            # Centripetal acceleration at rim (a_c = ω^2 * r)
            self._properties['rim_centripetal_acceleration'] = (
                angular_velocity**2 * self.radius
            )
            
            # Tangential velocity at rim (v_t = ω * r)
            self._properties['rim_tangential_velocity'] = (
                angular_velocity * self.radius
            )
            
            # Effective gravity at rim (g_eff = g - a_c)
            # This is a simplified calculation as the gravity varies across the disc
            self._properties['effective_rim_gravity'] = (
                self._properties['gravity_at_edge'] - self._properties['rim_centripetal_acceleration']
            )
        
        # Add relativistic properties
        # Schwarzschild radius (r_s = 2GM/c^2)
        self._properties['schwarzschild_radius'] = (
            Decimal('2') * constants.G * self.mass / (constants.SPEED_OF_LIGHT ** 2)
        )
        
        # Gravitational time dilation at surface edge (sqrt(1 - 2GM/(rc^2)))
        time_dilation_factor = Decimal('1') - (
            Decimal('2') * constants.G * self.mass / (self.radius * constants.SPEED_OF_LIGHT ** 2)
        )
        # Ensure we don't try to take square root of negative number
        if time_dilation_factor > Decimal('0'):
            self._properties['gravitational_time_dilation'] = time_dilation_factor.sqrt()
        else:
            self._properties['gravitational_time_dilation'] = Decimal('0')
        
        # Gravity at maximum radius (edge)
        self._properties['gravity_at_max_radius'] = self._properties['gravity_at_edge']
        
        # Total energy (U + K)
        total_energy = self._properties.get('gravitational_potential_energy', Decimal('0'))
        if 'kinetic_energy' in self._properties:
            total_energy += self._properties['kinetic_energy']
        self._properties['total_energy'] = total_energy
        
        # Vibrational frequency approximation (simplified model)
        # Using sqrt(G*m/(r*h^2)) as a rough approximation for the fundamental mode
        self._properties['vibrational_frequency'] = (
            (constants.G * self.mass / (self.radius * self.thickness**2)).sqrt() / (Decimal('2') * constants.PI)
        )