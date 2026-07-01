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



def pedir_nombre():
    nombre = input('nombre del usuario: ').strip()
    return nombre