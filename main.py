from menu import mostrar_menu
from usuarios import mostrar_usuarios, agregar_usuario, buscar_usuario, actualizar_ciudad, eliminar_usuario
from entradas import pedir_datos_usuario, pedir_nombre




usuarios = [
    {"nombre": "Edwin", "edad": 24, "ciudad": "Medellín"},
    {"nombre": "Angie", "edad": 21, "ciudad": "Medellín"},
    {"nombre": "Liliana", "edad": 39, "ciudad": "Yolombó"}
]


while True: 
     
  mostrar_menu()  
  opcion = input('Elige una opcion: ')

  if opcion == '1':
      mostrar_usuarios(usuarios)
  elif opcion == '2':
      nombre,edad,ciudad = pedir_datos_usuario()
      agregar_usuario(usuarios,nombre, edad, ciudad)
  elif opcion == '3':
      nombre = pedir_nombre()
      usuario = buscar_usuario(usuarios, nombre)
      if usuario is not None:
        print(f'{usuario["nombre"]} | {usuario["edad"]} | {usuario["ciudad"]}')
      else:
          print('usuario no encontrado')
  elif opcion == '4':
      
      while True:
          nombre = pedir_nombre()
          buscar_nombre = buscar_usuario(usuarios, nombre)
          ciudad = input('ciudad nueva: ').strip()
          if buscar_nombre is not None:
            actualizar_ciudad(buscar_nombre, ciudad)
            break
          else:
             print('Nombre no encontrado')
  elif opcion == '5':
      nombre = pedir_nombre
      usuario = buscar_usuario(usuarios,nombre)
      if usuario is not None:
        eliminar_usuario(usuarios, usuario)
      else:
          print('usuario no encontrado')
  elif opcion == '6':
     print('Saliendo...')
     break
  else:
     print('Opcion invalida, elige entre 1 y 6')
    

