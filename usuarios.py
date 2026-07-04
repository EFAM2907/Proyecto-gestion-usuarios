import json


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
    
def cargar_usuarios(ruta):
    
    try :
      with open(ruta) as archivo:
          usuarios = json.load(archivo)
    except:
        print('no se encontro la ruta')
        usuarios = []  
        
    return usuarios

def guardar_usuarios(ruta, usuarios):
    with open(ruta, 'w',  encoding="utf-8") as archivo:
        json.dump(usuarios, archivo, indent=4)