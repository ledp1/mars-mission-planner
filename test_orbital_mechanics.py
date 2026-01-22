"""
Unit tests for orbital mechanics calculations
"""

import pytest
from orbital_mechanics import OrbitalMechanics
import numpy as np


def test_hohmann_transfer():
    """Test Hohmann transfer calculation"""
    # Earth to Mars transfer
    transfer = OrbitalMechanics.earth_mars_hohmann()
    
    assert transfer['semi_major_axis'] > 0
    assert transfer['transfer_time_days'] > 0
    assert transfer['total_delta_v'] > 0
    assert 200 < transfer['transfer_time_days'] < 300  # Should be ~260 days


def test_circular_velocity():
    """Test circular velocity calculation"""
    # Earth's orbital velocity (approximate)
    earth_radius = 1.496e11  # 1 AU in meters
    v = OrbitalMechanics.circular_velocity(earth_radius)
    
    # Should be approximately 30 km/s
    assert 29000 < v < 31000


def test_kepler_third_law():
    """Test Kepler's third law"""
    # Earth's orbital period
    earth_radius = 1.496e11  # 1 AU
    period = OrbitalMechanics.kepler_third_law(earth_radius)
    period_days = period / 86400
    
    # Should be approximately 365 days
    assert 360 < period_days < 370


def test_launch_window_angle():
    """Test launch window phase angle calculation"""
    angle = OrbitalMechanics.launch_window_angle()
    
    # Phase angle should be between 0 and 180 degrees
    assert 0 < angle < 180


def test_synodic_period():
    """Test synodic period calculation"""
    synodic = OrbitalMechanics.synodic_period()
    
    # Earth-Mars synodic period is approximately 780 days
    assert 700 < synodic < 800


def test_mission_delta_v():
    """Test mission delta-v breakdown"""
    delta_v = OrbitalMechanics.mission_delta_v_breakdown(include_landing=False)
    
    assert delta_v['earth_escape'] > 0
    assert delta_v['mars_capture'] > 0
    assert delta_v['total_transit'] > 0


def test_trajectory_points():
    """Test trajectory point generation"""
    earth_radius = 1.496e11
    mars_radius = 2.279e11  # Approximate
    
    x, y = OrbitalMechanics.trajectory_points(earth_radius, mars_radius, 50)
    
    assert len(x) == 50
    assert len(y) == 50
    assert all(np.isfinite(x))
    assert all(np.isfinite(y))


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
