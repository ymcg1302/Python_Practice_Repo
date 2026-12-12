import matplotlib.pyplot as plt
from pathlib import Path
from Emitter import Emitter
from Vec3 import Vec3

OUTPUT_DIR = "/home/s5700252/ASE_2026/PythonCode/ASEPythonCode/Lab6/Hou_Part_02/"

def plot_particles(particles, colors, scale): #sometimes more effective than unit testing so you can see a realistic output of your work -> good for your project
    fig = plt.figure()
    ax = fig.add_subplot(111, projection="3d")
    x = [p.x for p in particles]
    y = [p.y for p in particles]
    z = [p.z for p in particles]

    ax.scatter(x,z,y, s=scale, c=colors) # order of matplotlib
    ax.set_xlim([-2 ,2])
    ax.set_ylim([-2 ,2])
    ax.set_zlim([0 ,4])

    plt.show()

def main():
    e = Emitter(Vec3(0, 0, 0), 1000)
    colors = [] # numerica data can be processed to do multiple things with it, processes particles and color, sent to matplotlib, you can pass in particle scale as well
    positions = []
    scale = []

    # for i in range(1000):
        # e.write_geo(f"{OUTPUT_DIR}/part.{i:04}.geo")
        # # e.write_geo(f"test.geo")

        # e.update(0.01)
        # print(f"finished frame {i}")
    for _ in range(700) :
        e.render()
        positions.append(e.particles[0].position)
        scale.append(e.particles[0].scale)
        colors.append((e.particles[0].color.x, e.particles[0].color.y, e.particles[0].color.z)) # multiple rebirths with diff colors
        e.update(0.01) # need to have direction and position but because they are random, to test you would have to have known values 

        print("---------------------")

    plot_particles(positions, colors, scale)

if __name__ == "__main__":
    Path(OUTPUT_DIR).mkdir(exist_ok=True, parents=True)
    main()

