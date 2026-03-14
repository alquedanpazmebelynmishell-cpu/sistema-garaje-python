import tkinter as tk
from modelos.vehiculo import Vehiculo
from servicios.garaje_servicio import GarajeServicio


class AppGaraje:

    def __init__(self, root):

        self.root = root
        self.root.title("Sistema de Gestión de Garaje")

        self.servicio = GarajeServicio()

        # etiquetas
        tk.Label(root, text="Placa").grid(row=0, column=0)
        tk.Label(root, text="Marca").grid(row=1, column=0)
        tk.Label(root, text="Propietario").grid(row=2, column=0)

        # entradas
        self.txt_placa = tk.Entry(root)
        self.txt_marca = tk.Entry(root)
        self.txt_propietario = tk.Entry(root)

        self.txt_placa.grid(row=0, column=1)
        self.txt_marca.grid(row=1, column=1)
        self.txt_propietario.grid(row=2, column=1)

        # botones
        btn_agregar = tk.Button(root, text="Agregar vehículo", command=self.agregar)
        btn_limpiar = tk.Button(root, text="Limpiar", command=self.limpiar)

        btn_agregar.grid(row=3, column=0)
        btn_limpiar.grid(row=3, column=1)

        # lista
        self.lista = tk.Listbox(root, width=50)
        self.lista.grid(row=4, column=0, columnspan=2)

    def agregar(self):

        placa = self.txt_placa.get()
        marca = self.txt_marca.get()
        propietario = self.txt_propietario.get()

        vehiculo = Vehiculo(placa, marca, propietario)

        self.servicio.agregar_vehiculo(vehiculo)

        self.lista.insert(tk.END, vehiculo.mostrar())

        self.limpiar()

    def limpiar(self):

        self.txt_placa.delete(0, tk.END)
        self.txt_marca.delete(0, tk.END)
        self.txt_propietario.delete(0, tk.END)