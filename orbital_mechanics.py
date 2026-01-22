"""
Orbital Mechanics Calculations for Mars Mission Planning

This module implements core orbital mechanics calculations including:
- Hohmann transfer orbits
- Delta-v calculations
- Launch window optimization
- Planetary ephemeris
"""

import numpy as np
from scipy.optimize import minimize_scalar
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional


# Physical constants
G = 6.67430e-11  # Gravitational constant (m^3 kg^-1 s^-2)
SUN_MASS = 1.989e30  # kg
AU = 1.496e11  # Astronomical unit in meters

# Planetary orbital parameters (semi-major axis in AU, eccentricity)
PLANETS = {
    'earth': {
        'a': 1.000,  # AU
        'e': 0.0167,
        'period': 365.25,  # days
        'mass': 5.972e24,  # kg
        'radius': 6.371e6,  # m
        'mu': 3.986004418e14  # Standard gravitational parameter (m^3/s^2)
    },
    'mars': {
        'a': 1.524,  # AU
        'e': 0.0934,
        'period': 686.98,  # days
        'mass': 6.417e23,  # kg
        'radius': 3.390e6,  # m
        'mu': 4.282837e13  # Standard gravitational parameter (m^3/s^2)
    }
}


class OrbitalMechanics:
    """Core orbital mechanics calculations"""
    
    @staticmethod
    def kepler_third_law(semi_major_axis: float, central_mass: float = SUN_MASS) -> float:
        """
        Calculate orbital period using Kepler's third law
        
        Args:
            semi_major_axis: Semi-major axis in meters
            central_mass: Mass of central body in kg (default: Sun)
            
        Returns:
            Period in seconds
        """
        return 2 * np.pi * np.sqrt(semi_major_axis**3 / (G * central_mass))
    
    @staticmethod
    def circular_velocity(radius: float, central_mass: float = SUN_MASS) -> float:
        """
        Calculate circular orbital velocity
        
        Args:
            radius: Orbital radius in meters
            central_mass: Mass of central body in kg
            
        Returns:
            Velocity in m/s
        """
        return np.sqrt(G * central_mass / radius)
    
    @staticmethod
    def hohmann_transfer(r1: float, r2: float, central_mass: float = SUN_MASS) -> Dict:
        """
        Calculate Hohmann transfer orbit parameters
        
        Args:
            r1: Initial circular orbit radius (m)
            r2: Final circular orbit radius (m)
            central_mass: Mass of central body (kg)
            
        Returns:
            Dictionary with transfer parameters
        """
        # Semi-major axis of transfer orbit
        a_transfer = (r1 + r2) / 2
        
        # Velocities in circular orbits
        v1 = OrbitalMechanics.circular_velocity(r1, central_mass)
        v2 = OrbitalMechanics.circular_velocity(r2, central_mass)
        
        # Velocity at periapsis of transfer orbit (departure)
        v_peri = np.sqrt(G * central_mass * (2/r1 - 1/a_transfer))
        
        # Velocity at apoapsis of transfer orbit (arrival)
        v_apo = np.sqrt(G * central_mass * (2/r2 - 1/a_transfer))
        
        # Delta-v required
        delta_v1 = v_peri - v1  # Departure burn
        delta_v2 = v2 - v_apo   # Arrival burn
        total_delta_v = abs(delta_v1) + abs(delta_v2)
        
        # Transfer time (half the period of transfer orbit)
        period = OrbitalMechanics.kepler_third_law(a_transfer, central_mass)
        transfer_time = period / 2
        
        return {
            'semi_major_axis': a_transfer,
            'departure_velocity': v_peri,
            'arrival_velocity': v_apo,
            'delta_v_departure': delta_v1,
            'delta_v_arrival': delta_v2,
            'total_delta_v': total_delta_v,
            'transfer_time': transfer_time,
            'transfer_time_days': transfer_time / 86400
        }
    
    @staticmethod
    def earth_mars_hohmann() -> Dict:
        """
        Calculate Hohmann transfer from Earth to Mars
        
        Returns:
            Dictionary with transfer parameters
        """
        earth_radius = PLANETS['earth']['a'] * AU
        mars_radius = PLANETS['mars']['a'] * AU
        
        return OrbitalMechanics.hohmann_transfer(earth_radius, mars_radius)
    
    @staticmethod
    def launch_window_angle() -> float:
        """
        Calculate the required phase angle for Earth-Mars Hohmann transfer
        
        Returns:
            Phase angle in degrees
        """
        earth_period = PLANETS['earth']['period'] * 86400  # Convert to seconds
        mars_period = PLANETS['mars']['period'] * 86400
        
        # Transfer time
        transfer = OrbitalMechanics.earth_mars_hohmann()
        transfer_time = transfer['transfer_time']
        
        # Angular velocities
        omega_earth = 2 * np.pi / earth_period
        omega_mars = 2 * np.pi / mars_period
        
        # Phase angle at departure
        phase_angle = np.pi - omega_mars * transfer_time
        
        return np.degrees(phase_angle)
    
    @staticmethod
    def synodic_period() -> float:
        """
        Calculate synodic period (time between launch windows)
        
        Returns:
            Synodic period in days
        """
        earth_period = PLANETS['earth']['period']
        mars_period = PLANETS['mars']['period']
        
        synodic = 1 / (1/earth_period - 1/mars_period)
        return abs(synodic)
    
    @staticmethod
    def next_launch_windows(count: int = 5) -> List[Dict]:
        """
        Calculate next optimal launch windows
        
        Args:
            count: Number of launch windows to calculate
            
        Returns:
            List of launch window dates and parameters
        """
        windows = []
        synodic = OrbitalMechanics.synodic_period()
        
        # Approximate next window (this is simplified - real calculations
        # require precise ephemeris data)
        base_date = datetime.now()
        
        for i in range(count):
            window_date = base_date + timedelta(days=synodic * i)
            transfer = OrbitalMechanics.earth_mars_hohmann()
            
            windows.append({
                'launch_date': window_date.isoformat(),
                'arrival_date': (window_date + timedelta(days=transfer['transfer_time_days'])).isoformat(),
                'transfer_time_days': transfer['transfer_time_days'],
                'total_delta_v': transfer['total_delta_v'],
                'phase_angle_deg': OrbitalMechanics.launch_window_angle()
            })
        
        return windows
    
    @staticmethod
    def mission_delta_v_breakdown(include_landing: bool = False) -> Dict:
        """
        Calculate complete delta-v budget for Mars mission
        
        Args:
            include_landing: Whether to include surface landing delta-v
            
        Returns:
            Dictionary with delta-v breakdown
        """
        transfer = OrbitalMechanics.earth_mars_hohmann()
        
        # Low Earth Orbit (LEO) circularization
        leo_altitude = 200e3  # 200 km
        earth_radius = PLANETS['earth']['radius']
        leo_radius = earth_radius + leo_altitude
        
        # Earth escape (simplified - assumes circular parking orbit)
        v_leo = OrbitalMechanics.circular_velocity(leo_radius, PLANETS['earth']['mass'])
        v_escape = np.sqrt(2 * PLANETS['earth']['mu'] / leo_radius)
        delta_v_earth_escape = v_escape - v_leo
        
        # Mars capture (circularization at low Mars orbit)
        mars_altitude = 300e3  # 300 km
        mars_radius = PLANETS['mars']['radius']
        mars_orbit_radius = mars_radius + mars_altitude
        v_mars_orbit = OrbitalMechanics.circular_velocity(mars_orbit_radius, PLANETS['mars']['mass'])
        
        # Approximate Mars approach velocity
        v_approach = transfer['arrival_velocity']
        delta_v_mars_capture = v_approach - v_mars_orbit
        
        breakdown = {
            'earth_escape': delta_v_earth_escape,
            'hohmann_transfer': transfer['total_delta_v'],
            'mars_capture': abs(delta_v_mars_capture),
            'total_transit': delta_v_earth_escape + transfer['total_delta_v'] + abs(delta_v_mars_capture)
        }
        
        if include_landing:
            # Mars landing (aerobraking + propulsive landing)
            # This is simplified - real missions use aerobraking
            delta_v_landing = 500  # m/s for propulsive landing after aerobraking
            breakdown['mars_landing'] = delta_v_landing
            breakdown['total_mission'] = breakdown['total_transit'] + delta_v_landing
        
        return breakdown
    
    @staticmethod
    def trajectory_points(r1: float, r2: float, num_points: int = 100) -> Tuple[np.ndarray, np.ndarray]:
        """
        Generate points along Hohmann transfer trajectory
        
        Args:
            r1: Initial orbit radius (m)
            r2: Final orbit radius (m)
            num_points: Number of points to generate
            
        Returns:
            Tuple of (x_coords, y_coords) in meters
        """
        a = (r1 + r2) / 2
        e = (r2 - r1) / (r2 + r1)
        
        # True anomaly values
        nu = np.linspace(0, np.pi, num_points)
        
        # Distance from focus
        r = a * (1 - e**2) / (1 + e * np.cos(nu))
        
        # Cartesian coordinates
        x = r * np.cos(nu)
        y = r * np.sin(nu)
        
        return x, y
