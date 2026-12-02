print("Hello, Git!")
print("Este es un ejemplo de un programa en Python que imprime un mensaje en la consola.")
print("\n")
while (True):
    user_input = input("Escribe 'salir' para terminar el programa: ")
    if user_input.lower() == 'salir':
        print("Saliendo del programa. ¡Hasta luego!")
        break
    else:
        print(f"Has escrito: {user_input}. Intenta de nuevo.")
