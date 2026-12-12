from Particle import Particle
from Vec3 import Vec3
import pytest

def test_particle_construct():
    p = Particle()
    assert p
    assert p.position == Vec3()
    assert p.direction == Vec3()
    assert p.color == Vec3()
    assert p.max_life == 1000 
    assert p.life == 0
    assert p.scale == pytest.approx(1.0)

def test_setters():
    pos = Vec3(1,2,3)
    dir = Vec3(3,4,5)
    color = Vec3(1,1,1)
    max_life = 22
    life = 10
    scale = 0.4
    p = Particle(pos, dir, color, max_life, life, scale)
    assert p.position == pos
    assert p.direction == dir
    assert p.color == color
    assert p.max_life == max_life
    assert p.life == life
    assert p.scale == scale 
