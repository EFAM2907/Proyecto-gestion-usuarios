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