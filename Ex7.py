def bubbleSort(self):                           # Ordenar comparando valores adjs.
      for last in range(self.__nItems-1, 0, -1):  # e subir
         for inner in range(last):                # o loop interno vai até o último
            if self.__a[inner] > self.__a[inner+1]:  # Se o item for menor
               self.swap(inner, inner+1)          # que o item adjacente, trocar


Rest = bubbleSort(7)
print(Rest)