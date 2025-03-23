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
        
        # Convert all inputs to Decimal
        self.radius = self._to_decimal(radius)
        self.thickness = self._to_decimal(thickness)
        self.mass = self._to_decimal(mass)
        self.rotational_frequency = None if rotational_frequency is None else self._to_decimal(rotational_frequency)
        
        # Calculate and store system properties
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
        self._properties['moment_of_inertia_axial'] = (
            Decimal('0.5') * self.mass * self.radius**2
        )
        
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
        
        # If rotational frequency is provided, calculate rotational properties
        if self.rotational_frequency is not None:
            # Angular velocity (ω = 2π * frequency)
            angular_velocity = Decimal('2') * constants.PI * self.rotational_frequency
            self._properties['angular_velocity'] = angular_velocity
            
            # Rotational kinetic energy (E_rot = 1/2 * I * ω^2)
            self._properties['rotational_kinetic_energy'] = (
                Decimal('0.5') * self._properties['moment_of_inertia_axial'] * angular_velocity**2
            )
            
            # Angular momentum (L = I * ω)
            self._properties['angular_momentum'] = (
                self._properties['moment_of_inertia_axial'] * angular_velocity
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