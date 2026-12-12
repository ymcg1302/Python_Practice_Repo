from Vec3 import Vec3
from Particle import Particle
from Random import Random
import random

GRAVITY = Vec3(0,-9.8,0)

class Emitter:
    def __init__(self, pos: Vec3, num_particles: int):
        self._position = pos
        self._num_particles = num_particles
        self._particles = []
        self._init_particles ()

    def _init_particles(self):
        for _ in range(self._num_particles):
            particle = self.create_particle()
            self._particles.append(particle)

    def create_particle(self):
        EMIT_DIR = Vec3(0,1,0)
        SPREAD = 15
        direction = EMIT_DIR * Random.random_positive_float() + Random.random_vector_on_sphere() * SPREAD
        direction.y = abs(direction.y)
        max_life = random.randint(10, 50)
        color = Random.random_positive_vec3()
        pos = Vec3(self._position.x, self._position.y, self._position.z)
        return Particle(pos, direction, color, max_life, 0, 1.0)

    def update(self, dt: float) -> None:
        for i, particle in enumerate(self._particles): # iterate through the list, update the list
            particle.direction += GRAVITY * dt * 0.5 # based on the ballistics equation (see Teams)
            particle.position += particle.direction * dt # position is changing, direction stays the same
            particle.life += 1 #if particles reach max life recreate it 
            particle.scale += 0.1 # scale 
            if particle.life > particle.max_life or particle.position.y <= 0:
                self._particles[i] = self.create_particle() # if particles reach max life recreate it 


    @property
    def particles(self):
        return self._particles
    
    @property
    def position(self):
        return self._position 

    @property
    def num_particles(self):
        return self._num_particles

    def render(self):
        for p in self.particles:
            print(p)

    def write_geo(self, filename: str) -> None:
        with open(filename, "w") as file:
            file.write("PGEOMETRY V5\n") #version 5
            file.write(f"NPoints {len(self._particles)} NPrims 1\n")
            file.write("NPointGroups 0 NPrimGroups 0\n")
            file.write("NPointAttrib 2 NVertexAttrib 0 NPrimAttrib 1 NAttrib 0 \n") #for scale and colors
            file.write("PointAttrib \n")
            file.write("Cd 3 float 1 1 1\n") #default to white
            file.write("pscale 1 float 1\n")
            for p in self.particles:
                file.write(f"{p.position.x} {p.position.y} {p.position.z} 1 (")
                file.write(f"{p.color.x} {p.color.y} {p.color.z} {p.scale}) \n")
            file.write("PrimAttrib\n")
            file.write("generator 1 index 1 papi\n")
            file.write(f"Part {len(self._particles)} ")
            index_values = [i for i in range(len(self.particles))]
            file.write(" ".join(map(str, index_values))) # add to "" the result of the map operation, map index values to the constructor string 
            file.write(" [0]\n")
            file.write("beginExtra\nendExtra\n")
