from menu import mostrar_menu




usuarios = [
    {"nombre": "Edwin", "edad": 24, "ciudad": "Medellín"},
    {"nombre": "Angie", "edad": 21, "ciudad": "Medellín"},
    {"nombre": "Liliana", "edad": 39, "ciudad": "Yolombó"}
]




def mostrar_usuarios(usuarios):
    for usuario in usuarios:
        print(f'{usuario["nombre"]} | {usuario["edad"]} | {usuario["ciudad"]}')    
        
def agregar_usuario(usuarios, nombre, edad, ciudad):
    usuarios.append({'nombre': nombre, 'edad': edad, 'ciudad':ciudad})
  
def buscar_usuario(usuarios, nombre):
    for usuario in usuarios:
        if usuario['nombre'].lower()== nombre.lower():
         return usuario
    return None
def actualizar_ciudad( nombre, ciudad):
     nombre['ciudad'] = ciudad

def eliminar_usuario(usuarios, usuario):
    usuarios.remove(usuario)
def pedir_datos_usuario():
    nombre = input('Escribe el nombre de usuario: ')
    while nombre.strip() == '':
        print('nombre no valido')  
        nombre = input('Escribe el nombre de usuario: ')
    while True:
          try:
              edad = int(input('edad del usuario: '))
              break
          except:
              print('deben ser numeros')
              
    ciudad = input('ciudad del usuario: ')
    
    return nombre, edad, ciudad          


while True: 
     
  mostrar_menu()  
  opcion = input('Elige una opcion: ')

  if opcion == '1':
      mostrar_usuarios(usuarios)
  elif opcion == '2':
      nombre,edad,ciudad = pedir_datos_usuario()
      agregar_usuario(usuarios,nombre, edad, ciudad)
  elif opcion == '3':
      nombre = input('nombre de usuario: ').strip()
      usuario = buscar_usuario(usuarios, nombre)
      if usuario is not None:
        print(f'{usuario["nombre"]} | {usuario["edad"]} | {usuario["ciudad"]}')
      else:
          print('usuario no encontrado')
  elif opcion == '4':
      
      while True:
          nombre = input('nombre de usuario: ').strip()
          buscar_nombre = buscar_usuario(usuarios, nombre)
          ciudad = input('ciudad nueva: ').strip()
          if buscar_nombre is not None:
            actualizar_ciudad(buscar_nombre, ciudad)
            break
          else:
             print('Nombre no encontrado')
  elif opcion == '5':
      nombre = input('nombre del usuario a elimar: ').strip()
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
    

