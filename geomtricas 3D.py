
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np

def pedir_centro_y_radio(figura):
    while True:
        try:
            x = float(input(f"Ingrese x del centro (0 a 10) para {figura}: "))
            y = float(input(f"Ingrese y del centro (0 a 10) para {figura}: "))
            z = float(input(f"Ingrese z del centro (0 a 10) para {figura}: "))
            r = float(input(f"Ingrese el radio (mayor a 0, menor a 5) para {figura}: "))
            if r > 0 and r < 5:
                if (0 <= x - r and x + r <= 10 and
                    0 <= y - r and y + r <= 10 and
                    0 <= z - r and z + r <= 10):
                    return x, y, z, r
                else:
                    print("Error: La figura se sale de la gráfica. Intente de nuevo.")
            else:
                print("Error: El radio no es válido. Intente de nuevo.")
        except ValueError:
            print("Error: Ingrese un número válido.")

def calcular_vertices_cubo(xc, yc, zc, r):
    vertices = []
    for dx in [-r, r]:
        for dy in [-r, r]:
            for dz in [-r, r]:
                vertices.append((xc + dx, yc + dy, zc + dz))
    return vertices

def dibujar_cubo(vertices):
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    x, y, z = zip(*vertices)
    ax.scatter(x, y, z, c='blue', s=100)
    conexiones = [
        (0,1),(0,2),(0,4),(1,3),(1,5),(2,3),(2,6),(3,7),
        (4,5),(4,6),(5,7),(6,7)
    ]
    for inicio, fin in conexiones:
        ax.plot([x[inicio], x[fin]], [y[inicio], y[fin]], [z[inicio], z[fin]], color='red')
    ax.set_xlim(0,10)
    ax.set_ylim(0,10)
    ax.set_zlim(0,10)
    plt.title("Cubo")
    plt.show()

def calcular_vertices_triangulo(xc, yc, zc, r):
    # Triángulo 3D: vértices distribuidos en los tres ejes
    puntos = [
        (xc + r, yc, zc),      # Vértice en eje X
        (xc, yc + r, zc),      # Vértice en eje Y
        (xc, yc, zc + r)       # Vértice en eje Z
    ]
    # Validar que todos los puntos estén en el rango
    for x, y, z in puntos:
        if not (0 <= x <= 10 and 0 <= y <= 10 and 0 <= z <= 10):
            return None
    return puntos

def dibujar_triangulo(puntos):
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    x, y, z = zip(*puntos)
    ax.scatter(x, y, z, c='green', s=100)
    conexiones = [(0,1),(1,2),(2,0)]
    for inicio, fin in conexiones:
        ax.plot([x[inicio], x[fin]], [y[inicio], y[fin]], [z[inicio], z[fin]],[x[inicio],z[inicio]],[x[fin],z[fin]] color='orange')
    ax.set_xlim(0,10)
    ax.set_ylim(0,10)
    ax.set_zlim(0,10)
    plt.title("Triángulo")
    plt.show()

def dibujar_esfera(xc, yc, zc, r):
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    u = np.linspace(0, 2 * np.pi, 30)
    v = np.linspace(0, np.pi, 30)
    x = xc + r * np.outer(np.cos(u), np.sin(v))
    y = yc + r * np.outer(np.sin(u), np.sin(v))
    z = zc + r * np.outer(np.ones(np.size(u)), np.cos(v))
    ax.plot_surface(x, y, z, color='purple', alpha=0.5)
    ax.set_xlim(0,10)
    ax.set_ylim(0,10)
    ax.set_zlim(0,10)
    plt.title("Esfera")
    plt.show()

def menu():
    print("Figuras Disponibles:\n1. Cubo\n2. Triangulo\n3. Esfera\n4. Salir")
    while True:
        opcion = input("Seleccione la figura (1, 2, 3 o 4): ")
        if opcion in ['1','2','3','4']:
            return opcion
        else:
            print("Opción inválida. Intente de nuevo.")


# Bucle principal para repetir el programa
while True:
    opcion = menu()
    if opcion == '1':
        xc, yc, zc, r = pedir_centro_y_radio("cubo")
        vertices = calcular_vertices_cubo(xc, yc, zc, r)
        dibujar_cubo(vertices)
    elif opcion == '2':
        while True:
            xc, yc, zc, r = pedir_centro_y_radio("triángulo")
            puntos = calcular_vertices_triangulo(xc, yc, zc, r)
            if puntos is not None:
                dibujar_triangulo(puntos)
                break
            else:
                print("Error: El triángulo se sale de la gráfica. Intente de nuevo.")
    elif opcion == '3':
        xc, yc, zc, r = pedir_centro_y_radio("esfera")
        dibujar_esfera(xc, yc, zc, r)
    elif opcion == '4':
        print("Programa finalizado. ¡Hasta luego!")
        break